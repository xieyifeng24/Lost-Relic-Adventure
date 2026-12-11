from utils import type_print

GOODS = [
    ("food", "Food", 5, "Restores 10 HP when eaten."),
    ("painkiller", "Painkiller", 12, "Restores 30 HP but costs 2 SAN."),
    ("wine", "Wine", 5, "Restores 5 SAN but costs 3 HP."),
    ("cigarettes", "Cigarettes", 12, "Restore 15 SAN but cost 8 HP."),
    ("dagger", "Dagger", 10, "Adds 2 Attack while equipped."),
    ("longsword", "Longsword", 24, "Adds 5 Attack while equipped."),
    ("shield", "Shield", 10, "Adds 2 Defense while equipped."),
    ("armor", "Full Body Armor", 24, "Adds 5 Defense while equipped."),
    ("cloak", "Cloak of Invisibility", 20, "Blocks the next HP attack. Single use."),
]


def visit_shop(player):
    print()
    type_print("You reach the far bank. The last plank falls into the river. A shop bell rings.")
    type_print("A light comes on in a crooked little shop. You step inside.")
    type_print("Behind the counter, a merchant holds a thermometer against a gold coin.")

    print()
    type_print('Merchant: "Still warm. My last customer is due tomorrow."')
    type_print('Merchant: "Bound for the castle? Its chest counts every coin. Take one and it whispers your name."')
    type_print('He pockets the coin. "One of each on the shelf. Take a look."')

    sold = set()
    valid_choices = [str(number) for number in range(1, len(GOODS) + 1)]

    while True:
        print()
        type_print(f"Your gold: {player.Gold}")
        print()

        for number, (item_id, name, price, effect) in enumerate(GOODS, 1):
            status = "Sold out" if item_id in sold else "1 left"
            type_print(f"  {number}. {name} | {price} gold | {effect} | {status}")

        type_print("  0. Leave the shop")
        print()
        choice = input("Enter an item number: ").strip()

        if choice == "0":
            print()
            type_print("The bell rings again as you leave and climb the steps toward the castle.")
            print()
            return

        if choice not in valid_choices:
            type_print(f"Enter a number from 0 to {len(GOODS)}.")
            continue

        item_id, name, price, _ = GOODS[int(choice) - 1]
        print()

        if item_id in sold:
            type_print('The merchant points at the empty shelf. "Already in your pocket."')
        elif player.Gold < price:
            type_print(f"Not enough gold. You need {price - player.Gold} more.")
        elif player.manage_gold(-price):
            player.inventory.append(item_id)
            sold.add(item_id)
            type_print(f"Added {name} to your inventory.")
            type_print(f"Gold remaining: {player.Gold}.")


if __name__ == "__main__":
    from player import Player

    demo = Player()
    demo.Gold = 20
    visit_shop(demo)
    type_print(f"Inventory: {', '.join(demo.inventory) or 'Empty'}")
