
import random
from contextlib import ExitStack
from unittest.mock import patch

import boss
import guide
import main
import merchant
import player
import scenes
from boss_question import CLUES, RIDDLES


class Jump(Exception):
    pass


def read(prompt):
    value = input(prompt)
    key = value.strip().lower()
    if key in ("/next", "/boss", "/end") or (key == "n" and "(y/n)" not in prompt):
        raise Jump(key)
    return value


def demo_guide(hero):
    # The guide draws from the end. Offer the mascot clue first.
    class GuideOrder:
        @staticmethod
        def shuffle(keys):
            keys.sort(key=lambda key: key == "pet")

    others = random.sample([key for key in CLUES if key != "pet"], 2)
    clues = {key: CLUES[key] for key in (*others, "pet")}
    return guide.visit_guide(hero, clues=clues, rng=GuideOrder)


def demo_shop(hero):
    highest_price = max(price for _, _, price, _ in merchant.GOODS)
    if hero.Gold < highest_price:
        hero.change_gold(highest_price - hero.Gold, "Demo shop bonus")
    merchant.visit_shop(hero)


def opening(hero):
    main.show_story()
    hero.naming()
    hero.show_status()


class DemoDeck:
    """Control the original battle through its rng and input hooks."""
    order = ("fare", "pause", "race", "pet")

    def __init__(self, skip):
        self.skip = skip
        self.rounds = 0
        self.skipped = skip

    def randint(self, low, high):
        return self.order.index('pet') + 1

    def shuffle(self, items):
        if isinstance(items[0], tuple):
            items.sort(key=lambda entry: self.order.index(entry[0]), reverse=True)
            if self.rounds:
                self.skip = True
            return
        self.rounds += 1
        correct = items[0]
        random.shuffle(items)
        self.answer = items.index(correct)

    def reply(self, prompt):
        if not self.skip:
            try:
                return read(prompt)
            except Jump:
                self.skip = True
                self.skipped = True
        # Fast-forward to the original ending without adding hidden points.
        return str(1 + self.answer)


def final_battle(hero, skip=False):
    deck = DemoDeck(skip)
    questions = [q for q in RIDDLES if q[0] in deck.order]

    # Keep a low-health traveler alive through the four demonstration rounds.
    def protect_stat(change, stat):
        def protected(amount, reason="", **kwargs):
            before = getattr(hero, stat)
            change(amount, reason, **kwargs)
            if getattr(hero, stat) < 1:
                setattr(hero, stat, 1)
            return getattr(hero, stat) - before
        return protected

    def visible_print(*args, **kwargs):
        if not deck.skip:
            print(*args, **kwargs)

    def award(*args):
        if not deck.skip:
            return player.Player.add_score(hero, *args)

    with ExitStack() as stack:
        for module in (boss, player):
            stack.enter_context(patch.object(module, "print", visible_print, create=True))
        stack.enter_context(patch.object(boss, "input", deck.reply, create=True))
        stack.enter_context(patch.object(hero, "add_score", award))
        stack.enter_context(patch.object(hero, "change_hp", protect_stat(hero.change_hp, "HP")))
        stack.enter_context(patch.object(hero, "change_san", protect_stat(hero.change_san, "San")))
        outcome = boss.battle(hero, main.open_bag, questions, rng=deck)
        return "skipped" if deck.skipped else outcome


def run_demo():
    hero = player.Player()
    hero.Name = "Traveler"
    stages = (opening, scenes.scene_forest, scenes.scene_river, scenes.scene_castle)
    with ExitStack() as stack:
        for module in (main, merchant, guide, scenes, player):
            stack.enter_context(patch.object(module, "input", read, create=True))
        stack.enter_context(patch.object(scenes.randomquzzle, "draw_forest_puzzles", return_value=()))
        stack.enter_context(patch.object(scenes.randomquzzle, "draw_river_puzzles", return_value=()))
        stack.enter_context(patch.object(scenes, "visit_guide", demo_guide))
        stack.enter_context(patch.object(scenes, "visit_shop", demo_shop))
        # Return from the original basement before either door puzzle.
        stack.enter_context(patch.object(scenes, "puzzle_iron_door", return_value=False))
        stack.enter_context(patch.object(hero, "record_ranking", return_value=None))

        for stage in stages:
            try:
                stage(hero)
            except Jump as jump:
                if jump.args[0] == "/end":
                    final_battle(hero, skip=True)
                    return "skipped"
                if jump.args[0] == "/boss":
                    break
            if not hero.is_alive():
                break

        if hero.is_alive():
            scenes.sub_boss_room(hero)
            try:
                result = final_battle(hero)
            except Jump:  # Skip from inside the inventory.
                final_battle(hero, skip=True)
                return "skipped"
            if result == "skipped":
                return result
            if result == "victory":
                main.victory(hero)
                return result
        with patch.object(main, "input", return_value=""):
            main.game_over(hero)
        return "defeat"


if __name__ == "__main__":
    run_demo()
