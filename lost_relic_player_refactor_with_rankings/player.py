import csv
from datetime import datetime
from pathlib import Path


class Player:
    RANKING_FILE = Path(__file__).with_name("rankings.csv")
    MAX_HP = 100
    MAX_SAN =100

    def __init__(self):
        self.Name = None
        self.HP = self.MAX_HP
        self.San = 10
        self.Attack = 10
        self.Defense = 5
        self.Gold = 0
        self.invisible = False
        self.score = 0
        self.delayed_effects = []
        self.san_loss_rate = 1.0
        self.reached_boss = False
        self.clues = {}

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

    # Check whether the player is alive (without printing).
    def is_alive(self):
        return self.HP > 1 and self.San > 1

    # Compatibility method: check and display the corresponding ending.
    def alive(self):
        if self.HP <= 1:
            print("\n===== ENDING 1: BLEEDING OUT =====")
            print("Your adventure has come to an end.")
            return False
        if self.San <= 1:
            print("\n===== ENDING 2: LOST IN MADNESS =====")
            print("Your adventure has come to an end.")
            return False
        return True

    # Centralized HP modification. Damage can optionally ignore defense.
    def change_hp(self, amount, reason="", apply_defense=True):
        if not self.is_alive():
            return 0
        before = self.HP

        if amount < 0:
            if self.invisible:
                self.invisible = False
                print("The cloak crumbles to dust... you avoid the attack!")
                return 0

            damage = -amount
            if apply_defense:
                damage = max(1, damage - self.effective_defense())
            self.HP = max(0, self.HP - damage)
            actual = self.HP - before
            print(f"You take {-actual} damage! HP: {self.HP}")
        elif amount > 0:
            self.HP = min(self.MAX_HP, self.HP + amount)
            actual = self.HP - before
            print(f"HP increased by {actual}. HP: {self.HP}")
        else:
            actual = 0

        if reason:
            print(f"  [HP {actual:+}] {reason}")
        self.alive()
        return actual

    # Centralized SAN modification. The river bonus can reduce SAN losses.
    def change_san(self, amount, reason="", apply_loss_rate=True):
        if not self.is_alive():
            return 0
        before = self.San
        adjusted = amount
        if amount < 0 and apply_loss_rate:
            adjusted = -round(abs(amount) * self.san_loss_rate)

        self.San = max(0, min(self.MAX_SAN, self.San + adjusted))
        actual = self.San - before
        if reason:
            print(f"  [SAN {actual:+}] {reason}")
        self.alive()
        return actual

    def manage_gold(self, amount):
        if self.Gold + amount < 0:
            print("Not enough gold!")
            return False
        self.Gold += amount
        return True

    def change_gold(self, amount, reason=""):
        if not self.is_alive() or not self.manage_gold(amount):
            return False
        if reason:
            print(f"  [Gold {amount:+}] {reason}")
        return True

    def mark_boss_reached(self):
        self.reached_boss = True

    def has_reached_boss(self):
        return self.reached_boss

    def get_clue(self, key, default="No clue available."):
        return self.clues.get(key, default)

    def has_clue(self, key):
        return key in self.clues

    def add_score(self, amount, reason=""):
        if not self.is_alive():
            return self.score
        self.score = max(0, self.score + amount)
        if reason:
            print(f"  [Score {amount:+}] {reason}")
        return self.score

    def has_item(self, item):
        return item in self.inventory

    def queue_effect(self, stat, amount, reason=""):
        self.delayed_effects.append((stat, amount, reason))

    def resolve_delayed_effects(self):
        effects = self.delayed_effects[:]
        self.delayed_effects.clear()
        if effects:
            print("\n-- Earlier events begin to take effect --")

        for stat, amount, reason in effects:
            if not self.is_alive():
                break
            if stat == "hp":
                self.change_hp(amount, reason)
            elif stat == "san":
                self.change_san(amount, reason)
            elif stat == "coins":
                if self.manage_gold(amount) and reason:
                    print(f"  [Gold {amount:+}] {reason}")
            elif stat == "score":
                self.add_score(amount, reason)

    def add_clue(self, key, clue, price=0):
        if price and not self.manage_gold(-price):
            return False
        self.clues[key] = clue
        self.add_item("clue:" + key)
        return True

    def reduce_san_loss_rate(self, factor):
        self.san_loss_rate *= factor
        return self.san_loss_rate

    def show_game_status(self):
        print(f"[Status] HP {self.HP}/{self.MAX_HP} | "
              f"SAN {self.San}/{self.MAX_SAN} | "
              f"Gold {self.Gold} | Score {self.score}")
        print("Inventory:", ", ".join(self.inventory) or "Empty")


    # Save this completed run to the persistent ranking document.
    def record_ranking(self):
        ranking_file = self.RANKING_FILE
        ranking_file.parent.mkdir(parents=True, exist_ok=True)
        file_exists = ranking_file.exists() and ranking_file.stat().st_size > 0

        with ranking_file.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["name", "score", "completed_at"])
            if not file_exists:
                writer.writeheader()
            writer.writerow({
                "name": self.Name or "Unknown",
                "score": self.score,
                "completed_at": datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S"),
            })
        print(f"Ranking record saved to: {ranking_file.name}")

    # Read all saved records and sort them by score.
    def get_rankings(self):
        ranking_file = self.RANKING_FILE
        if not ranking_file.exists():
            return []
        try:
            with ranking_file.open("r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                records = [{
                    "name": row.get("name", "Unknown"),
                    "score": int(row.get("score", 0)),
                    "completed_at": row.get("completed_at", ""),
                } for row in reader]
            return sorted(records, key=lambda record: record["score"], reverse=True)
        except (OSError, ValueError, csv.Error) as error:
            print(f"Could not read rankings: {error}")
            return []

    # Display the top records; all records remain stored in the CSV document.
    def show_rankings(self, limit=10):
        print("\n========== RANKINGS ==========")
        rankings = self.get_rankings()
        if not rankings:
            print("No completed games have been recorded yet.")
            input("\nPress Enter to return to the menu...")
            return

        print(f"{'Rank':<6}{'Player':<20}{'Score':>8}   Completed at")
        print("-" * 62)
        for index, record in enumerate(rankings[:limit], start=1):
            print(f"{index:<6}{record['name'][:18]:<20}{record['score']:>8}   {record['completed_at']}")
        print(f"\nShowing top {min(limit, len(rankings))} of {len(rankings)} records.")
        input("\nPress Enter to return to the menu...")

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

    # Backward-compatible aliases; new modules should call change_hp/change_san.
    def control_hp(self, amount):
        return self.change_hp(amount)

    def control_san(self, amount):
        return self.change_san(amount, apply_loss_rate=False)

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
            self.change_hp(10, "Using food", apply_defense=False)

        elif item == "painkiller":
            self.change_hp(30, "Using painkiller", apply_defense=False)
            self.change_san(-2, "Painkiller side effect")

        elif item == "wine":
            self.change_san(5, "Using wine")
            self.change_hp(-3, "Wine side effect", apply_defense=False)

        elif item == "cigarettes":
            self.change_san(15, "Using cigarettes")
            self.change_hp(-8, "Cigarette side effect", apply_defense=False)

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