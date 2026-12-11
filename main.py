from utils import type_print
from player import Player
from scenes import run_scenes
from boss import battle, DEMO_RIDDLES
import time
def show_menu():
    print("\n====================================")
    print("        LOST RELIC ADVENTURE")
    print("====================================")
    print("1. Start Game")
    print("2. Rankings")
    print("3. Exit")
    print("====================================")
def show_story():
    print("\n========== THE BEGINNING ==========\n")
    type_print("You are a young adventurer.")
    time.sleep(1)
    type_print("One morning, you discover a mysterious letter outside your door.")
    print("    __________________")
    print("   / _______________ /|")
    print("  /_________________/ |")
    print("  | \\             / | |")
    print("  |   \\         /   | /")
    print("  |_____\\___/_______|/")
    time.sleep(1)
    type_print("Inside the letter is an ancient treasure map.")
    time.sleep(1)
    print("      _______________")
    print("    /  N    /\\      )")
    print("   / W+E   /  \\   (")
    print("  /  S   . . . .  )")
    print(" /_______________('")
    type_print("It reveals the location of a forgotten castle")
    type_print("hidden deep within a mysterious forest.")
    time.sleep(1)
    type_print("\nDriven by curiosity, you decide to follow the map")
    type_print("and uncover the secrets of the Lost Relic.")
    input("\nPress Enter to continue...")
def show_player_status():
    def start_game():
        player = Player()

        show_story()
        player.naming()
        player.show_status()

        show_chapter(1, "The Ancient Forest")

def show_rankings():
    print("\n========== RANKINGS ==========")

def game_over():
    print("\n====================================")
    print("             GAME OVER")
    print("====================================")
    print("Your adventure has come to an end.")

    input("\nPress Enter to return to the menu...")

def open_bag(player, key):
    print(player.clues.get(key, "No clue available."))
    player.show_inventory()

    item = input("Enter an item to use: ").strip()

    if item:
        player.use_item(item)


def victory(player):
        score = calculate_score(player)

        print("\n====================================")
        print("              VICTORY")
        print("====================================")
        print("You have defeated the Relic Guardian!")
        print("Player:", player.Name)
        print("Remaining HP:", player.HP)
        print("Remaining Sanity:", player.San)
        print("Total Gold:", player.Gold)
        print("Final Score:", score)

        input("\nPress Enter to return to the menu...")

def start_game():
    show_story()
    player = Player()
    player.reached_boss = False
    player.naming()
    player.show_status()
    run_scenes(player)

    if player.HP <= 1 or player.San <= 1:
        game_over()
        return

    result = battle(player, open_bag, DEMO_RIDDLES)

    if result == "victory":
        victory(player)
    else:
        game_over()


def main():
    while True:
        show_menu()
        choice = input("Please select: ").strip()
        if choice == "1":
            start_game()
        elif choice == "2":
            show_rankings()
        elif choice == "3":
            print("Thank you for playing!")
            break
        else:
            print("Invalid choice. Please try again.")

main()