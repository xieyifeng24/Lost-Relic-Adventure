"""Call visit_shop(player) once at the end of Chapter 2, after the river crossing."""

# The third field is the provisional price in gold. Edit it to set the final price.
# Each row contains the inventory ID, display name, price, and effect.
GOODS = [
    ("food", "Food", 5, "Restores 10 HP when eaten."),
    ("painkiller", "Painkiller", 12, "Restores 30 HP when taken."),
    ("wine", "Wine", 5, "Restores 5 Sanity when consumed."),
    ("cigarettes", "Cigarettes", 12, "Restore 15 Sanity when used."),
    ("dagger", "Dagger", 10, "Adds 2 Attack while equipped."),
    ("longsword", "Longsword", 24, "Adds 5 Attack while equipped."),
    ("shield", "Shield", 10, "Adds 2 Defense while equipped."),
    ("armor", "Full Body Armor", 24, "Adds 5 Defense while equipped."),
    ("cloak", "Cloak of Invisibility", 20, "Blocks the boss's next attack. Single use."),
]


def visit_shop(player):
    """Use player.gold and inventory.add_item(id), which returns False if rejected."""
    print("You reach the far bank. The last plank falls into the river. A shop bell rings.")
    print("A light comes on in a crooked little shop. You step inside.")
    print("Behind the counter, a merchant holds a thermometer against a gold coin.")
    print('Merchant: "Still warm. My last customer is due tomorrow."')
    print('Merchant: "Bound for the castle? Its chest counts every coin. Take one and it whispers your name."')
    print('He pockets the coin. "One of each on the shelf. Take a look."')
    sold = set()
    while True:
        print(f"\nYour gold: {player.gold}")
        for number, (item_id, name, price, effect) in enumerate(GOODS, 1):
            status = "Sold out" if item_id in sold else "1 left"
            print(f"{number}. {name} | {price} gold | {effect} | {status}")
        choice = input("Enter an item number, or 0 to leave: ").strip()
        if choice == "0":
            print("The bell rings again as you leave and climb the steps toward the castle.")
            return
        if choice not in "1 2 3 4 5 6 7 8 9".split():
            print("Enter a single digit from 0 to 9.")
            continue
        item_id, name, price, _ = GOODS[int(choice) - 1]
        if item_id in sold:
            print('The merchant points at the empty shelf. "Already in your pocket."')
        elif player.gold < price:
            print(f"Not enough gold. You need {price - player.gold} more.")
        elif player.inventory.add_item(item_id) is False:
            print("Your inventory could not accept the item. You keep your gold.")
        else:
            player.gold -= price
            sold.add(item_id)
            print(f"Added {name} to your inventory. Gold remaining: {player.gold}.")


if __name__ == "__main__":
    from types import SimpleNamespace

    items = []
    demo = SimpleNamespace(gold=20, inventory=SimpleNamespace(add_item=items.append))
    visit_shop(demo)
    print("Demo inventory:", items)
