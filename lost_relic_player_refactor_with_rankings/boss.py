"""Stone guardian encounter. The caller owns the player and shared item effects."""
import random
from player import Player

BOSS_HP = 200
MIN_ROUNDS = 5
# Replace None entries with (stable_id, question, accepted_answers, true_value, target).
# target must be "hp" or "san". Guide clues should use the same stable_id.
RIDDLE_SLOTS = [None] * 20
DEMO_RIDDLES = [
    ("echo", "I have no mouth, yet I  give you back the last words you spoke. What am I?", ("echo", "an echo"), 12, "san"),
    ("map", "Fold me up and a whole forest fits in your pocket. My trees never grow leaves. What am I?", ("map", "a map"), 14, "hp"),
    ("shadow", "With a torch behind you, I enter the doorway first. Put it out and I vanish. What am I?", ("shadow", "my shadow", "a shadow"), 10, "san"),
    ("name", "I belong to you, but your companions say me more often than you do. What am I?", ("name", "my name", "your name"), 13, "san"),
    ("steps", "As you cross the snowy bridge, what do you leave behind with every step?", ("footprint", "a footprint", "footprints", "tracks"), 11, "hp"),
]


def battle(player, open_bag, riddles=None, *, rng=None):
    """open_bag(player, riddle_id) uses an item or shows a purchased clue.
    Return from the bag to resume the same turn.
    Returns 'victory', 'hp_defeat', or 'san_defeat' for the caller's game record.
    """
    pool = [r for r in (RIDDLE_SLOTS if riddles is None else riddles) if r is not None]
    if not pool:
        raise ValueError("Fill RIDDLE_SLOTS or pass a riddle bank before starting.")
    for key, question, answers, value, target in pool:
        if not key or not question or not answers or isinstance(answers, str) or value <= 0 or target not in ("hp", "san"):
            raise ValueError("Invalid riddle entry.")
    rng = rng or random.Random()
    deck = []
    remaining = BOSS_HP
    turn = 0
    print("The statue rises before the treasure chest. Five stone rings bind its heart. With each riddle, one comes loose.")
    while remaining > 0 and player.is_alive():
        turn += 1
        if not deck:
            deck = pool.copy()
            rng.shuffle(deck)
        key, question, answers, value, target = deck.pop()
        print(f"\nRound {turn} | Guardian HP {remaining} | Your HP {player.HP} | Sanity {player.San}")
        print(f"The guardian speaks first: {question} [True value: {value} | A wrong answer costs {target.upper()}]")
        while True:
            reply = input("Enter your answer, /bag to open your inventory, or /skip to give up: ").strip().casefold()
            if reply == "/bag":
                open_bag(player, key)
                if not player.is_alive():
                    break
                continue
            if not reply:
                continue
            if reply != "/skip" and reply in {a.strip().casefold() for a in answers}:
                damage = value + player.effective_attack()
                floor = 1 if turn < MIN_ROUNDS else 0
                after = max(floor, remaining - damage)
                print(f"The stone cracks. The guardian loses {remaining - after} HP.")
                if floor and remaining - damage < 1:
                    print("The remaining rings protect its last point of HP.")
                remaining = after
            elif target == "hp":
                player.change_hp(-value, "Wrong answer to the guardian", apply_defense=True)
            else:
                before = player.San
                player.change_san(-value, "Wrong answer to the guardian")
                print(f"The guardian strikes back. You lose {before - player.San} SAN.")
            break
        if not player.is_alive():
            break
    if player.HP <= 1:
        print("The answer comes to you just as your arms buckle against the flagstones. Your last coin rolls across the threshold, beyond your reach.")
        return "hp_defeat"
    if player.San <= 1:
        print("Your steps are steady. The guardian asks your name. You tell it the price of a gold coin. You sit beside the chest and wait for someone else to answer.")
        return "san_defeat"
    print("The guardian falls to its knees. Stone knuckles drop one by one. Its chest splits and coins spill down the steps, uncovering a small box engraved with your name.")
    print("At last, the lost relic. Inside the box lies a letter. You recognize the greeting that first drew you from home.")
    print("The letter breaks off at the first riddle. You write in the answer. In both lines, old ink and fresh, the same letter i is missing its dot.")
    print("You set out holding the map upside down. Now you could sketch the crossing with your eyes shut and explain every answer along the way. You turn the map over and draw the way home.")
    print("On the way down, you see one window still lit among the trees. In your pocket, one empty envelope remains.")
    return "victory"


if __name__ == "__main__":
    def demo_bag(player, key):
        print("Purchased clue:", player.get_clue(key, "You have no clue for this riddle."))
        player.show_inventory()
        item = input("Enter food or cloak to use it, or press Enter to return: ").strip()
        if item:
            player.use_item(item)

    hero = Player()
    hero.add_item("food")
    hero.add_item("cloak")
    hero.add_clue("echo", "Listen to the valley.")
    battle(hero, demo_bag, DEMO_RIDDLES)
