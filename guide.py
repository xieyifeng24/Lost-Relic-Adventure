import random
from utils import type_print

CLUE_PRICE = 5
MAX_CLUES = 10

CLUES = {
    "echo": "A valley sends your voice back.",
    "map": "Think of something you can fold and carry.",
    "shadow": "Notice where the torch is relative to you.",
    "name": "Strangers often ask for this when they meet.",
    "steps": "Look back at what you left in the snow."
}


def visit_guide(player, clues=None, *, rng=None):
    catalog = CLUES if clues is None else clues
    rng = random if rng is None else rng

    if not hasattr(player, "clues"):
        player.clues = {}

    print()
    type_print("Beyond the forest, you hear the river. A stranger crouches beside a milestone, slipping letters into his own shadow one by one.")
    type_print("You draw near to ask the way. He puts away the last letter and makes room for you on the dry half of the stone.")

    print()
    type_print('Guide: "The castle? I went there when I was young. I came back with a pocketful of gold, but I could not remember the first thing the guardian asked me."')

    remaining = [key for key in catalog if key not in player.clues]
    rng.shuffle(remaining)
    bought = 0
    limit = min(MAX_CLUES, len(remaining))

    if remaining:
        print()
        type_print('He fans out a handful of wax-sealed notes. "A few questions have come back to me over the years. Draw one, pay for one."')
        type_print(f"Each note costs {CLUE_PRICE} gold. You may buy up to {limit} of the available notes. Every clue is different. Only the guardian knows which riddles it will ask.")

        while bought < limit and remaining:
            print()
            type_print(f"Gold: {player.Gold} | Clues bought: {bought}/{limit}")

            if player.Gold < CLUE_PRICE:
                type_print(f'Guide: "You need {CLUE_PRICE - player.Gold} more gold to buy a note."')
                break

            type_print("1. Buy a random clue")
            type_print("0. Leave")
            choice = input("Enter a number: ").strip()

            if choice == "0":
                break
            if choice != "1":
                type_print("Please enter 1 or 0.")
                continue

            key = remaining[-1]
            if not player.manage_gold(-CLUE_PRICE):
                type_print("Not enough gold to buy a note.")
                break

            player.inventory.append("clue:" + key)
            player.clues[key] = catalog[key]
            remaining.pop()
            bought += 1

            print()
            type_print(f"Clue added to inventory: {catalog[key]}")
            type_print(f"Gold remaining: {player.Gold}")

    if bought == MAX_CLUES:
        print()
        type_print('The guide gathers the remaining notes. "Ten. For the rest, you will have to listen for yourself."')
    elif not remaining:
        print()
        type_print('The guide turns his empty palms upward. "That is all I have for now."')

    print()
    type_print("You head for the river. When you look back, all that remains beside the milestone is half a dry stone.")
    print()

    return bought


if __name__ == "__main__":
    from player import Player

    hero = Player()
    hero.Gold = 20
    visit_guide(hero)
    type_print(f"Inventory: {', '.join(hero.inventory) or 'Empty'}")
