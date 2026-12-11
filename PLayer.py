class Player:
    MAX_HP = 100
    MAX_SAN = 20

    def __init__(self):
        self.Name = None
        self.HP = self.MAX_HP
        self.San = 10
        self.Attack = 10
        self.Defense = 5
        self.Gold = 0
        self.invisible = False

        self.inventory = []

        # Equipment slots
        self.Equipped = {
            "weapon": None,
            "cloth": None,
            "offhand": None
        }

        # Equipment attributes
        self.EQUIPMENT_STATS = {
            "dagger": {"Attack": 2, "Defense": 0},
            "longsword": {"Attack": 5, "Defense": 0},
            "shield": {"Attack": 0, "Defense": 2},
            "armor": {"Attack": 0, "Defense": 5}
        }

    # Set player name
    def naming(self):
        name = input("Give the character a nice-sounding name: ").strip()

        while not name:
            name = input("Name can't be empty, please enter again: ").strip()

        self.Name = name

    # Check whether player is alive
    def alive(self):

        if self.HP <= 1:
            print("\n===== ENDING 1: BLEEDING OUT =====")
            print("Your legs give way. The darkness is warm, and you stop fighting it.")
            return False

        if self.San <= 1:
            print("\n===== ENDING 2: LOST IN MADNESS =====")
            print("The whispers finally make sense. You smile and walk into the dark.")
            return False

        return True

    # Calculate equipment bonus
    def equipment_bonus(self, attribute):
        bonus = 0

        for item in self.Equipped.values():
            if item is not None:
                bonus += self.EQUIPMENT_STATS[item][attribute]

        return bonus

    # Calculate effective attack
    def effective_attack(self):
        total_attack = self.Attack + self.equipment_bonus("Attack")

        return int(
            total_attack * (0.5 + 0.5 * self.San / self.MAX_SAN)  )

    # Calculate effective defense
    def effective_defense(self):
        total_defense = self.Defense + self.equipment_bonus("Defense")

        return int(
            total_defense * (0.5 + 0.5 * self.HP / self.MAX_HP) )

    # Display player status
    def show_status(self):
        print("\n========== PLAYER STATUS ==========")

        print("Name:", self.Name)
        print("HP:", self.HP, "/", self.MAX_HP)
        print("San:", self.San, "/", self.MAX_SAN)

        print(f"Attack: {self.effective_attack()} (base {self.Attack})")
        print(f"Defense: {self.effective_defense()} (base {self.Defense})")

        print("\n========== EQUIPMENT ==========")

        for slot, item in self.Equipped.items():
            print(f"{slot}: {item if item else 'Empty'}")

        print("\nGold:", self.Gold)

        input("\nPress Enter to continue...")

    # Control HP
    def control_hp(self, amount):#非道具hp和san变化时候调用
        if amount < 0:

            if self.invisible:
                self.invisible = False
                print("The cloak crumbles to dust... you avoid the attack!")
                return

            damage = max(1, -amount - self.effective_defense())

            self.HP = max(0, self.HP - damage)

            print(f"You take {damage} damage! HP: {self.HP}")

        elif amount > 0:
            self.HP = min(self.MAX_HP, self.HP + amount)
        self.alive()

    # Control San
    def control_san(self, amount):
        self.San = max(0, min(self.MAX_SAN, self.San + amount))
        self.alive()

    # Display inventory
    def show_inventory(self):
        print("\n========= INVENTORY =========")

        if not self.inventory:
            print("Your inventory is empty.")
            return

        item_count = {}

        for item in self.inventory:
            item_count[item] = item_count.get(item, 0) + 1

        for item, count in item_count.items():
            print(f"- {item} x{count}")

    # Add item
    def add_item(self, item):
        self.inventory.append(item)
        print(item, "has been added!")

    # Remove item
    def remove_item(self, item):
        if item in self.inventory:
            self.inventory.remove(item)
            print(item, "has been removed!")
        else:
            print("Item not found!")

    # Manage gold
    def manage_gold(self, amount):
        if self.Gold + amount < 0:
            print("Not enough gold!")
            return False

        self.Gold += amount
        return True

    # Buy item
    def buy_item(self, item, price):
        if price <= 0:
            print("Invalid price!")
            return False

        if self.manage_gold(-price):
            self.add_item(item)
            print(f"Purchased {item} successfully!")
            return True

        return False

    def use_item(self, item):
        if item not in self.inventory:
            print("Item not found!")
            return

        if item == "food":
            old_hp = self.HP
            self.HP = min(self.MAX_HP, self.HP + 10)
            print(f"HP increased to {self.HP} (+{self.HP - old_hp})")

        elif item == "painkiller":
            old_hp = self.HP
            self.HP = min(self.MAX_HP, self.HP + 30)
            self.control_san(-2)
            print(f"HP increased to {self.HP} (+{self.HP - old_hp}), San -2")

        elif item == "wine":
            self.control_san(5)
            self.HP = max(1, self.HP - 3)
            print(f"San increased to {self.San} (+5), but HP -3")

        elif item == "cigarettes":
            self.control_san(15)
            self.HP = max(1, self.HP - 8)
            print(f"San increased to {self.San} (+15), but HP -8")

        elif item == "cloak":
            self.invisible = True
            print("You are protected from the next attack!")

        else:
            print("This item can't be used!")
            return

        self.inventory.remove(item)
        self.alive()

    # Equip item
    def equip_item(self, item):

        if item not in self.inventory:
            print("Item not found!")
            return

        if item not in self.EQUIPMENT_STATS:
            print("This item cannot be equipped!")
            return

        # Determine equipment slot
        if item in ["dagger", "longsword"]:
            slot = "weapon"

        elif item == "armor":
            slot = "cloth"

        elif item == "shield":
            slot = "offhand"

        # Get old equipment
        old_item = self.Equipped[slot]

        if old_item == item:
            print("This item is already equipped!")
            return

        # Replace equipment
        self.Equipped[slot] = item

        # Remove new equipment from inventory
        self.inventory.remove(item)

        # Return old equipment to inventory
        if old_item is not None:
            self.inventory.append(old_item)
            print(f"{old_item} returned to inventory!")

        print(f"{item} equipped successfully!")

        print("Current Attack:", self.effective_attack())
        print("Current Defense:", self.effective_defense())

    # Unequip item
    def unequip_item(self, slot):

        if slot not in self.Equipped:
            print("Invalid equipment slot!")
            return

        if self.Equipped[slot] is None:
            print("Nothing to unequip!")
            return

        item = self.Equipped[slot]

        self.Equipped[slot] = None
        self.inventory.append(item)

        print(f"{item} unequipped successfully!")