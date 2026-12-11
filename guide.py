"""Call visit_guide(player) after Chapter 1. Clues and shop items use inventory.add_item(id)."""
import random

CLUE_PRICE = 5  # Adjust the provisional price per clue here.
MAX_CLUES = 10
CLUES = {}  # Fill with riddle ID -> hint text when the final riddles arrive.


def visit_guide(player, clues=None, *, rng=None):
    catalog = CLUES if clues is None else clues
    rng = random if rng is None else rng
    print("Beyond the forest, you hear the river. A stranger crouches beside a milestone, slipping letters into his own shadow one by one.")
    print("You draw near to ask the way. He puts away the last letter and makes room for you on the dry half of the stone.")
    print('Guide: "The castle? I went there when I was young. I came back with a pocketful of gold, but I could not remember the first thing the guardian asked me."')
    print('He fans out a handful of wax-sealed notes. "A few questions have come back to me over the years. Draw one, pay for one."')
    print(f"Each note costs {CLUE_PRICE} gold. You may buy up to {MAX_CLUES}. Every clue is different. Only the guardian knows which riddles it will ask.")
    remaining = list(catalog)
    rng.shuffle(remaining)
    bought = 0
    while bought < MAX_CLUES and remaining:
        print(f"Gold: {player.gold} | Clues bought: {bought}/{MAX_CLUES}")
        choice = input("Enter 1 to buy a random clue or 0 to leave: ").strip()
        if choice == "0":
            break
        if choice != "1":
            print("Please enter 1 or 0.")
            continue
        if player.gold < CLUE_PRICE:
            print(f"Not enough gold. You need {CLUE_PRICE - player.gold} more.")
            break
        key = remaining[-1]
        if player.inventory.add_item("clue:" + key) is False:
            print("Your inventory could not hold the note. You keep your gold.")
            break
        remaining.pop()
        bought += 1
        player.gold -= CLUE_PRICE
        print(f"Clue added to inventory: {catalog[key]} (Gold remaining: {player.gold})")
    if bought == MAX_CLUES:
        print('The guide gathers the remaining notes. "Ten. For the rest, you will have to listen for yourself."')
    elif not remaining:
        print('The guide turns his empty palms upward. "That is all I have for now."')
    print("You head for the river. When you look back, all that remains beside the milestone is half a dry stone.")
    return bought


if __name__ == "__main__":
    from types import SimpleNamespace

    # Demo clues use the IDs from the boss demo.
    demo = {"echo": "A valley sends your voice back.", "map": "Think of something you can fold and carry.",
            "shadow": "Notice where the torch is relative to you.", "name": "Strangers often ask for this when they meet.",
            "steps": "Look back at what you left in the snow."}
    items = []
    hero = SimpleNamespace(gold=20, inventory=SimpleNamespace(add_item=items.append))
    visit_guide(hero, demo)
    print("Inventory:", items)
