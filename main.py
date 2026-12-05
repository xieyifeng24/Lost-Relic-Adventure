def show_menu():
    print("\n====================================")
    print("        LOST RELIC ADVENTURE")
    print("====================================")
    print("1. Start Game")
    print("2. High Scores")
    print("3. Exit")
    print("====================================")
def show_story():
    print("\n========== THE BEGINNING ==========")
    print("You are a young adventurer.")
    print("One morning, you discover a mysterious letter")
    print("outside your door.")
    print("\nInside the letter is an ancient treasure map.")
    print("It reveals the location of a forgotten castle")
    print("hidden deep within a mysterious forest.")
    print("\nDriven by curiosity, you decide to follow the map")
    print("and uncover the secrets of the Lost Relic.")
    input("\nPress Enter to continue...")
def show_player_status():
    print("\n========== PLAYER STATUS ==========")
    print("HP:       100 / 100")
    print("Sanity:   100 / 100")
    print("Gold:     50")
    print("Attack:   10")
    print("Defense:  5")
    print("Inventory: Empty")
    input("\nPress Enter to continue...")

def show_chapter(number, name):
    print("\n====================================")
    print("CHAPTER", number)
    print(name)
    print("====================================")
    input("\nPress Enter to enter the chapter...")

def show_high_scores():
    print("\n========== HIGH SCORES ==========")
    print("High score system is under development.")

def game_over():
    print("\n====================================")
    print("             GAME OVER")
    print("====================================")
    print("Your adventure has come to an end.")

    input("\nPress Enter to return to the menu...")

def victory():
    print("\n====================================")
    print("              VICTORY")
    print("====================================")
    print("You have defeated the Relic Guardian!")
    print("The Lost Relic is finally yours!")
    input("\nPress Enter to return to the menu...")

def start_game():
    show_story()
    show_player_status()
    show_chapter(1, "The Ancient Forest")
    print("Chapter 1 module is under development.")

def main():
    while True:
        show_menu()
        choice = input("Please select: ").strip()
        if choice == "1":
            start_game()
        elif choice == "2":
            show_high_scores()
        elif choice == "3":
            print("Thank you for playing!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()