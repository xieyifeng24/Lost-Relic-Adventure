import random
from boss_question import CLUES, SECRET_IDS
from utils import type_print

CLUE_PRICE = 5

def visit_guide(player, clues=None, *, rng=None):
    catalog = CLUES if clues is None else clues
    rng = random if rng is None else rng
    remaining = [key for key in catalog if key in SECRET_IDS and key not in player.clues]
    rng.shuffle(remaining)
    print()
    print("================================")
    print("     EVENT: A MYSTERIOUS GUIDE")
    print("================================")
    type_print("\nAs you approach the river, a voice suddenly comes from behind you.")
    type_print('"Going to the castle, are you?"')
    type_print("An old man carrying a wooden staff slowly emerges from the shadows.")
    type_print("His face is hidden beneath a worn hood.")
    print("       /\\")
    print("      /  \\         /\\")
    print("     /____\\       /  \\")
    print("       ||        /____\\")
    print("       ||       / -  - \\")
    print("       ||       \\  __  /")
    print("       ||       /------\\")
    print("       ||      /  |  |  \\")
    print("       ||     /   |__|   \\")
    print("       ||    /    |__|    \\")
    print("      /  \\  /______________\\")
    print("   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    type_print('Guide: "Few people enter that castle, and even fewer return."')
    type_print("He looks at you silently for a moment.")
    type_print('Guide: "But if you insist on going, I may have something that could help you survive."')

    bought = 0
    while remaining:
        print(f"\nGold: {player.Gold}")
        if player.Gold < CLUE_PRICE:
            type_print('The stranger closes his hand.\n"Keep the rest for the crossing."')
            break
        print(f"1. Buy a clue ({CLUE_PRICE} gold)")
        print("0. Leave")
        choice = input("Enter a number: ").strip()
        if choice == "0":
            break
        if choice != "1":
            print("Please enter 1 or 0.")
            continue
        key = remaining.pop()
        if not player.add_clue(key, catalog[key], CLUE_PRICE):
            break
        bought += 1
        type_print(f'Clue: {catalog[key]}')

    print()
    if not remaining:
        type_print("The guide pauses. You get the feeling he's told you all he can.")
        type_print("Before you can thank him, he turns and walks back into the trees.")
    else:
        type_print("The guide gives you a quiet nod and walks back into the trees.")
    return bought

if __name__ == "__main__":
    from player import Player
    visit_guide(Player())
