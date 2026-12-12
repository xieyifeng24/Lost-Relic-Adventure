from utils import type_print
from player import Player
from scenes import run_scenes
from boss import battle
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
    type_print("It reveals the location of a forgotten castle hidden deep within a mysterious forest.")
    time.sleep(1)
    type_print("\nDriven by curiosity, you decide to follow the map and uncover the secrets of the Lost Relic.")
    input("\nPress Enter to continue...")


def show_rankings():
    Player().show_rankings()


def game_over(player):
    print("\n========== GAME OVER ==========")
    if player.HP <= 0:
        print("ENDING 1: BLEEDING OUT\n")
        type_print("Your arms buckle against the cold stone.\n"
                   "Your last coin rolls away, just beyond your reach.")
    else:
        print("ENDING 2: LOST IN MADNESS\n")
        type_print("The whispers finally make sense.\n"
                   "You sit down and wait for someone else to answer.")
    input("\nPress Enter to return to the menu...")


def open_bag(player):
    player.show_inventory()
    while player.inventory:
        item = input("Enter an item name or press Enter to return: ")
        if not item:
            return
        if item in player.inventory:
            if player.use_item(item):
                return
            continue
        print("Item not found. Try again.")


def victory(player):
    print("\n====================================")
    print("              VICTORY")
    print("====================================")
    print("You have defeated the lord of the castle!")
    print("Player:", player.Name)
    print("Remaining HP:", player.HP)
    print("Remaining Sanity:", player.San)
    print("Total Gold:", player.Gold)
    print("Final Score (including 1 point per remaining gold):", player.final_score)

    try:
        player.record_ranking()
    except OSError as error:
        print(f"Could not save your score: {error}")


def start_game():
    show_story()
    player = Player()
    player.naming()
    player.show_status()
    run_scenes(player)

    if not player.is_alive() or not player.has_reached_boss():
        game_over(player)
        return

    result = battle(player, open_bag)

    if result == "victory":
        victory(player)
    else:
        game_over(player)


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


if __name__ == "__main__":
    main()
