import csv
from datetime import datetime
from pathlib import Path


class Player:
    RANKING_FILE = Path(__file__).with_name("score.txt")
    MAX_HP = 100
    MAX_SAN = 100

    EQUIPMENT_STATS = {
        "dagger": {"Attack": 2, "Defense": 0},
        "longsword": {"Attack": 5, "Defense": 0},
        "shield": {"Attack": 0, "Defense": 2},
        "armor": {"Attack": 0, "Defense": 5},
    }

    def __init__(self):
        self.Name = None
        self.HP = self.MAX_HP
        self.San = self.MAX_SAN
        self.Attack = 10
        self.Defense = 5
        self.Gold = 15
        self.invisible = False
        self.score = 0
        self.delayed_effects = []
        self.san_loss_rate = 1.0
        self.has_torch = False
        self.has_medal = False
        self.has_ration = False
        self.reached_boss = False
        self.clues = {}

        self.Equipped = {}
        self.inventory = []

    # Set player name
    def naming(self):
        name = input("Give the character a nice-sounding name: ").strip()

        while not name:
            name = input("Name can't be empty, please enter again: ").strip()

        self.Name = name

    # Check whether the player is alive (without printing).
    def is_alive(self):
        return self.HP > 0 and self.San > 0

    # Centralized HP modification. Damage can optionally ignore defense.
    def change_hp(self, amount, reason="", apply_defense=True):
        if not self.is_alive():
            return 0
        before = self.HP

        if amount < 0:
            if self.invisible and apply_defense:
                self.invisible = False
                print("The cloak crumbles to dust. HP damage blocked.")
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

        else:
            actual = 0

        if reason and actual:
            print(f"  [HP {actual:+}] {reason}")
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
        if reason and actual:
            print(f"  [SAN {actual:+}] {reason}")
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
        return True

    def reduce_san_loss_rate(self, factor):
        self.san_loss_rate *= factor
        return self.san_loss_rate

    def show_game_status(self):
        print(f"\n{self.Name or 'Player'} | HP {self.HP}/{self.MAX_HP} | SAN {self.San}/{self.MAX_SAN}")
        print(f"Attack {self.effective_attack()} | Defense {self.effective_defense()} | "
              f"Gold {self.Gold} | Score {self.score}")

    @property
    def final_score(self):
        return self.score + self.Gold

    def record_ranking(self):
        ranking_file = self.RANKING_FILE
        ranking_file.parent.mkdir(parents=True, exist_ok=True)
        file_exists = ranking_file.exists() and ranking_file.stat().st_size > 0

        with ranking_file.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["name", "score", "hp", "san", "gold", "completed_at"])
            if not file_exists:
                writer.writeheader()
            writer.writerow({
                "name": self.Name or "Unknown",
                "score": self.final_score,
                "hp": self.HP,
                "san": self.San,
                "gold": self.Gold,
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
                records = []
                for row in reader:
                    try:
                        row["score"] = int(row["score"])
                    except (KeyError, TypeError, ValueError):
                        continue
                    if row.get("name") and row.get("completed_at"):
                        records.append(row)
            return sorted(records, key=lambda record: record["score"], reverse=True)
        except (OSError, ValueError, csv.Error) as error:
            print(f"Could not read rankings: {error}")
            return []

    # The menu shows the top ten. All victories stay in score.txt.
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
        return sum(self.EQUIPMENT_STATS[item][attribute] for item in self.Equipped.values())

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


        print("\nGold:", self.Gold)

        input("\nPress Enter to continue...")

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
            quantity = f" x{count}" if count > 1 else ""
            print(f"- {item}{quantity}")

    # Buy item
    def buy_item(self, item, price):
        if price <= 0:
            print("Invalid price!")
            return False

        if self.manage_gold(-price):
            self.inventory.append(item)
            return True

        return False

    def use_item(self, item):
        if item not in self.inventory:
            print("Item not found!")
            return False

        if item in self.EQUIPMENT_STATS:
            slot = "weapon" if item in ("dagger", "longsword") else item
            old = self.Equipped.get(slot)
            if old:
                self.inventory.append(old)
            self.Equipped[slot] = item
            self.inventory.remove(item)
            print(f"Equipped {item}. Attack {self.effective_attack()}, Defense {self.effective_defense()}")
            return True

        if item in ("food", "painkiller") and self.HP == self.MAX_HP:
            print("HP is full.")
            return False
        if item in ("wine", "cigarettes") and self.San == self.MAX_SAN:
            print("SAN is full.")
            return False
        if item == "cloak" and self.invisible:
            print("The cloak is already active.")
            return False

        if item == "food":
            self.change_hp(15, "Using food", apply_defense=False)

        elif item == "painkiller":
            self.change_hp(30, "Using painkiller", apply_defense=False)
            self.change_san(-8, "Painkiller side effect")

        elif item == "wine":
            self.change_san(15, "Using wine")
            self.change_hp(-3, "Wine side effect", apply_defense=False)

        elif item == "cigarettes":
            self.change_san(30, "Using cigarettes")
            self.change_hp(-8, "Cigarette side effect", apply_defense=False)

        elif item == "cloak":
            self.invisible = True
            print("The cloak blocks the next HP attack. SAN loss still applies.")
        else:
            print("This item can't be used!")
            return False
        self.inventory.remove(item)
        return True
