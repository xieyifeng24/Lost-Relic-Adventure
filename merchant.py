from utils import type_print

GOODS = [
    ("food", "Food", 5, "Restores 15 HP when eaten."),
    ("painkiller", "Painkiller", 12, "Restores 30 HP but costs 8 SAN."),
    ("wine", "Wine", 5, "Restores 15 SAN but costs 3 HP."),
    ("cigarettes", "Cigarettes", 12, "Restore 30 SAN but cost 8 HP."),
    ("dagger", "Dagger", 10, "Adds 2 Attack while equipped."),
    ("longsword", "Longsword", 24, "Adds 5 Attack while equipped."),
    ("shield", "Shield", 10, "Adds 2 Defense while equipped."),
    ("armor", "Full Body Armor", 24, "Adds 5 Defense while equipped."),
    ("cloak", "Cloak of Invisibility", 20, "Blocks one HP attack. SAN loss remains."),
]

def visit_shop(player):
    print()
    print("================================")
    print("     EVENT: A ROADSIDE SHOP")
    print("================================")
    type_print("\nAfter crossing the river, you notice a warm light in the distance.")
    type_print("A small wooden shop stands alone beside the path.")
    type_print("The smell of burning wood drifts through the open window.")
    type_print("Curious, you push open the door and step inside.")
    print("                  ~ ~")
    print("                 | |")
    print("          /\\_____|_|")
    print("         /          \\")
    print("        /____________\\")
    print("        |  MERCHANT  |")
    print("        |   _    __  |")
    print("        |  |_|  |  | |")
    print("        |       | o| |")
    print("        |_______|__|_|")
    print("      ~~~~~~~~~~~~~~~~~~")
    type_print('Merchant: "Welcome, traveler. You look like you have come a long way."')
    type_print("The merchant smiles and gestures toward the goods on his shelves.")
    type_print('Merchant: "The road ahead is dangerous. You might want to prepare yourself before continuing."')
    sold = set()
    valid_choices = [str(number) for number in range(1, len(GOODS) + 1)]

    name_width = max(len(item[1]) for item in GOODS)
    divider = "  " + "-" * (name_width + 3) + "-+----------+-" + "-" * max(len(item[3]) for item in GOODS)
    while player.is_alive():
        menu = [f"\nYour gold: {player.Gold}", "",
                f"  #  {'Item':<{name_width}} | {'Price':>8} | Effect", divider]
        for number, (item_id, name, price, effect) in enumerate(GOODS, 1):
            cost = "Sold out" if item_id in sold else f"{price} gold"
            menu.append(f"  {number}. {name:<{name_width}} | {cost:>8} | {effect}")
        menu.extend([divider, "  0. Leave the shop"])
        print("\n".join(menu))
        choice = input("Enter an item number: ").strip()

        if choice == "0":
            print()
            type_print("The bell rings again as you leave and climb the steps toward the castle.")
            print()
            return

        if choice not in valid_choices:
            print(f"Enter a number from 0 to {len(GOODS)}.")
            continue

        item_id, name, price, _ = GOODS[int(choice) - 1]
        print()

        if item_id in sold:
            type_print('The merchant points at the empty shelf.\n"That was my last one."')
        elif player.Gold < price:
            print(f"Not enough gold. You need {price - player.Gold} more.")
        elif player.buy_item(item_id, price):
            sold.add(item_id)
            print(f"Added {name} to your inventory.")
            print(f"Gold remaining: {player.Gold}.")
            action = "Equip" if item_id in player.EQUIPMENT_STATS else "Use"
            answer = input(f"{action} {name} now? (y/n): ").strip().lower()
            while answer not in ("y", "n", "yes", "no"):
                answer = input("Please enter y or n: ").strip().lower()
            if answer in ("y", "yes") and not player.use_item(item_id):
                print(f"{name} stays in your inventory.")


if __name__ == "__main__":
    from player import Player

    demo = Player()
    demo.Gold = 20
    visit_shop(demo)
    type_print(f"Inventory: {', '.join(demo.inventory) or 'Empty'}")
