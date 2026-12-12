import random
from player import Player
from boss_question import RIDDLES
from utils import type_print

BOSS_HP = 200
MIN_ROUNDS = 5
HP_PENALTY = 7
SAN_PENALTY = 14
SHOCK = 8

BOSS_ART = r"""
                _______
               /_______\
               |   /   |
               |_______|
          _____/_______\_____
         /###|           |###\
        /____|   .---.   |____\
        |    |  (     )  |    |
        |____|___'---'___|____|
        |____|===========|____|
          ||    |     |
      ====||====|     |
         |  |  /___ ___\
         |  |  |   |   |
         |  |  | /\| /\|
          \/   /____|____\
"""


def show_battle_status(player, remaining):
    print()
    for label, current, maximum in (
        ("Castle Lord HP", remaining, BOSS_HP),
        ("Your HP", player.HP, player.MAX_HP),
        ("Your SAN", player.San, player.MAX_SAN),
    ):
        filled = max(1, current * 20 // maximum) if current > 0 else 0
        bar = "#" * filled + "-" * (20 - filled)
        print(f"{label:<14}  [{bar}]  {current:>3}/{maximum}")


def battle(player, open_bag, riddles=None, *, rng=None):
    pool = [r for r in (RIDDLES if riddles is None else riddles) if r is not None]
    if not pool:
        raise ValueError("The riddle bank is empty.")
    for key, question, choices, value, target in pool:
        if not key or not question or not isinstance(choices, (tuple, list)) or len(choices) != 4 or len(set(choices)) != 4 or value <= 0 or target not in ("hp", "san"):
            raise ValueError("Invalid riddle entry.")
    rng = rng or random.Random()
    deck = []
    remaining = BOSS_HP
    turn = 0
    print("The statue rises before the treasure chest.")
    print(BOSS_ART)
    print("Five stone rings bind its heart. With each riddle, one comes loose.")
    print("Choose A-D or 1-4. Use /bag to open your inventory.")
    show_battle_status(player, remaining)
    while remaining > 0 and player.is_alive():
        turn += 1
        if not deck:
            deck = pool.copy()
            rng.shuffle(deck)
            if turn == 1:
                # Make one bought note useful during the five opening rounds.
                for i, entry in enumerate(deck):
                    if entry[0] in getattr(player, "clues", {}):
                        slot = -rng.randint(1, min(MIN_ROUNDS, len(deck)))
                        deck[i], deck[slot] = deck[slot], deck[i]
                        break
        key, question, choices, value, target = deck.pop()
        options = list(choices)
        rng.shuffle(options)
        while True:
            print(f"\nRound {turn}")
            if player.has_clue(key):
                print(f"Clue: {player.get_clue(key)}")
            print(question)
            for letter, option in zip("ABCD", options):
                print(f"  {letter}. {option}")
            if player.has_ration:
                print("Use /ration to eat the food from the crate.")
            reply = input("Choose A-D or 1-4, /bag for inventory, /skip to skip this question: ").strip().casefold()
            if reply == "/ration" and player.has_ration:
                if player.HP == player.MAX_HP:
                    print("HP is full.")
                else:
                    player.change_hp(15, "Eating the ration", apply_defense=False)
                    player.has_ration = False
                show_battle_status(player, remaining)
                continue
            if reply == "/bag":
                open_bag(player)
                show_battle_status(player, remaining)
                if not player.is_alive():
                    break
                continue
            if reply != "/skip":
                if len(reply) != 1 or reply not in "abcd1234":
                    print("Please choose A-D or 1-4.")
                    continue
                index = "abcd".index(reply) if reply in "abcd" else int(reply) - 1
            if reply != "/skip" and options[index] == choices[0]:
                damage = value + player.effective_attack()
                floor = 1 if turn < MIN_ROUNDS else 0
                after = max(floor, remaining - damage)
                print(f"The stone cracks. The lord of the castle loses {remaining - after} HP.")
                if floor and remaining - damage < 1:
                    print("The remaining rings protect its last point of HP.")
                remaining = after
                player.add_score(10, "Answering the lord of the castle")
            else:
                penalty = HP_PENALTY if target == "hp" else SAN_PENALTY
                blocked = target == "hp" and player.invisible
                if reply != "/skip" and player.has_medal and not blocked:
                    player.has_medal = False
                    penalty = 0
                    print('\n"You knelt before me in the thorns. I remember."')
                    print("The medal crumbles to dust. The statue holds back its blow.")
                if target == "hp":
                    player.change_hp(-(value + penalty))
                    player.change_san(-SHOCK, "Shock")
                else:
                    before = player.San
                    player.change_san(-(value + penalty))
                    print(f"The lord of the castle strikes back. You lose {before - player.San} SAN.")
            show_battle_status(player, remaining)
            break
    if player.HP <= 0:
        return "hp_defeat"
    if player.San <= 0:
        return "san_defeat"

    type_print("\nThe lord of the castle falls to his knees.\n"
               "Stone knuckles drop one by one. His chest splits open.\n"
               "Coins spill down the steps, uncovering a small box bearing your name.")
    type_print("\nAt last, the lost relic. Inside the box lies a letter.\n"
               "You recognize the greeting that first drew you from home.")
    type_print("\nThe letter breaks off at the first riddle. You write in the answer.\n"
               "In both lines, old ink and fresh, the same letter i is missing its dot.")
    type_print("\nYou set out holding the map upside down.\n"
               "Now you could sketch the crossing with your eyes shut and explain every answer along the way.\n"
               "You turn the map over and draw the way home.")
    type_print("\nOn the way down, you see one window still lit among the trees.\n"
               "In your pocket, one empty envelope remains.")
    return "victory"


if __name__ == "__main__":
    def demo_bag(player):
        player.show_inventory()
        item = input("Enter food or cloak to use it, or press Enter to return: ").strip()
        if item:
            player.use_item(item)

    hero = Player()
    hero.Gold = 25
    hero.buy_item("food", 5)
    hero.buy_item("cloak", 20)
    from boss_question import CLUES
    hero.clues = {"coat": CLUES["coat"]}
    battle(hero, demo_bag, RIDDLES)
