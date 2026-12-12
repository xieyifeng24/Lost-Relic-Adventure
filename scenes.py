import random

import randomquzzle
from player import Player
from utils import type_print
from guide import visit_guide
from merchant import visit_shop

def roll(percent):
    return random.randint(1, 100) <= percent


def select(prompt, options, choose=None):
    if choose is None:
        choose = input
    type_print(prompt)
    for key, label in options:
        print(f"  {key}. {label}")
    keys = [key for key, _ in options]
    while True:
        raw = choose("Enter a number: ").strip()
        if raw in keys:
            return raw
        print("  That option does not exist. Please try again.")


def answer_random_puzzle(puzzle, choose=None):
    options = [(str(number), label) for number, label in enumerate(puzzle.choices, 1)]
    return select(puzzle.display_text, options, choose) == puzzle.correct_choice


def recover(player, stat, amount, reason):
    if not player.is_alive():
        return
    if stat == "HP":
        restored = player.change_hp(amount, reason)
    else:
        restored = player.change_san(amount, reason)
    # Only one-time exploration rewards can turn surplus healing into points.
    bonus = (amount - restored) // 3
    if bonus:
        player.add_score(bonus, f"Unused {stat} recovery")


STATUE_HP = 21
STATUE_SCORE = 20
STATUE_SKIP_SAN = 14

BLUE_BERRY_HP = 13
YELLOW_BERRY_SAN = 18
YELLOW_BERRY_HP_LATER = 16
PURPLE_BERRY_HP = 16
PURPLE_BERRY_SAN = 6

STILL_WATER_POISON_PC = 35
STILL_WATER_POISON_SAN = 9
STILL_WATER_POISON_HP = 23
STILL_WATER_SAN = 20
FLOW_WATER_REFRESH_PC = 30
REFRESH_SAN = 10
SAN_LOSS_FACTOR = 0.75
FLOW_WATER_SAN = 7

TORCH_TAKE_PC = 75
TORCH_SAN = 6
TORCH_SCORE = 15
TORCH_BURN_HP = 22
TORCH_BURN_SAN = 6
TORCH_SKIP_SAN = 5
BASEMENT_DARK_SAN = 12
FOUNTAIN_SAN = 18
CHEST_COINS = 30
CHEST_SCORE = 25
CHEST_SAN = 8

FOREST_PUZZLE_COINS = 5
FOREST_PUZZLE_SCORE = 20
FOREST_PUZZLE_SAN = 10
RIVER_PUZZLE_COINS = 9
RIVER_PUZZLE_SCORE = 20
RIVER_PUZZLE_SAN = 12
DOOR_PUZZLE_SCORE = 30
DOOR_PUZZLE_HP = 21

MEDAL_ART = r"""
       .-----------.
     .'  +       +  '.
    /   .---------.   \
   |   /     /\    \   |
   |  |   __/  \__  |  |
   | +|   \      /  |+ |
   |  |    /_/\_\   |  |
   |   \           /   |
    \   '---------'   /
     '.  +       +  .'
       '-----------'
"""

TORCH_ART = r"""
          /\
      /\ /  \
     /  V    \ /\
    |         V  |
     \          /
      \________/
       |======|
       |//////|
        |////|
        |////|
        |////|
        |____|
"""

def sub_statue(player, choose=None):
    print("\n[Sub-scene · The Statue in the Thorns]")
    type_print("A broken stone statue kneels in the thorn bush, its face chiseled away.")
    type_print("You can't make out what it holds in its hands unless you reach into the thorns.")

    choice = select("What will you do?", [
        ("1", "Grit your teeth, tear through the thorns, and approach to worship"),
        ("2", "You want to, but you're afraid of getting hurt—take the long way around"),
    ], choose)

    if choice == "1":
        type_print("The thorns cut your forearm. You kneel and press your forehead to the cold stone.")
        player.change_hp(-STATUE_HP, "Tearing through the thorns")
        if not player.is_alive():
            return
        player.change_gold(5, "Offering recovered at the statue")
        player.add_score(STATUE_SCORE, "Completed the worship before the statue")
        player.has_medal = True
        print(MEDAL_ART)
        type_print("A dust-covered medal drops from the statue's palm, and you pin it to your chest.")
    else:
        type_print("You walk around the thorn bush. Long after you leave, you still feel someone watching you.")
        player.change_san(-STATUE_SKIP_SAN, "The thought of the statue won't leave you")


def sub_berries(player, choose=None):
    print("\n[Sub-scene · Wild Berries by the Roadside]")
    type_print("Three colors of berries hang on the bush. They all look edible—only look.")

    choice = select("Which kind will you pick?", [
        ("1", "The blue berries"),
        ("2", "The yellow berries"),
        ("3", "The purple berries"),
        ("4", "Pick none, and leave"),
    ], choose)

    if choice == "1":
        type_print("So sour that you squint, but the hollow feeling in your stomach is pushed down a little.")
        recover(player, "HP", BLUE_BERRY_HP, "Eating the blue berries")
    elif choice == "2":
        type_print("So sweet it's as if someone placed a candy on your tongue.")
        player.add_score(12, "Sampling the yellow berries")
        recover(player, "SAN", YELLOW_BERRY_SAN, "Eating the yellow berries")
        player.queue_effect("hp", -YELLOW_BERRY_HP_LATER, "Diarrhea caused by the wild berries")
        type_print("  ...Something, it seems, is going to happen before long.")
    elif choice == "3":
        type_print("The moment you bite down, your throat starts to burn. You steady yourself against the tree trunk and see your hands trembling.")
        player.change_hp(-PURPLE_BERRY_HP, "Eating the purple berries, and a fever sets in")
        player.change_san(-PURPLE_BERRY_SAN, "Eating the purple berries, your mind grows clouded")
        if player.is_alive():
            player.Attack += 3
            print("  [Attack +3] Feverish strength until the end of the run.")
    else:
        player.add_score(6, "Resisting temptation")
        type_print("You pull your outstretched hand back. A very soft sound comes from deep in the woods.")


def puzzle_forest(player, choose=None):
    print("\n[Puzzle · The Whispering Stone]")
    type_print("Beside the path stands a stone engraved with a riddle.")
    type_print("I have roots but never walk, and a crown but never rule. What am I?")

    choice = select("Choose your answer:", [
        ("1", "A king"),
        ("2", "A tree"),
        ("3", "A river"),
    ], choose)

    resolve_forest_answer(player, choice == "2")
    if player.is_alive():
        type_print("A TREE symbol is carved beneath the riddle. You remember it.")


def resolve_forest_answer(player, correct):
    if correct:
        type_print("The stone glows softly. You have solved its riddle.")
        player.change_gold(FOREST_PUZZLE_COINS, "Solving the forest riddle")
        player.add_score(FOREST_PUZZLE_SCORE, "Solving the forest riddle")
    else:
        type_print("A hollow whisper echoes through the trees. Your head begins to ache.")
        player.change_san(-FOREST_PUZZLE_SAN, "Incorrect answer to the forest riddle")


def scene_forest(player, choose=None):
    print("\n" + "=" * 46)
    print("Chapter 1 · The Ancient Forest")
    print("=" * 46)
    print("         /\\")
    print("    /\\  /  \\     /\\")
    print("   /  \\/    \\   /  \\")
    print("  /    \\    /\\ /    \\")
    print(" /______\\  /  \\______\\")
    print("    ||    /____\\  ||")
    print("____||_______||___||____")
    type_print("\nThe daytime forest is so quiet that not a single bird calls. The fallen leaves lie thick.\nStepping on them feels like stepping on someone's breathing.")
    player.resolve_delayed_effects()

    if player.is_alive():
        sub_statue(player, choose)
    if player.is_alive():
        sub_berries(player, choose)
    if player.is_alive():
        puzzle_forest(player, choose)
    if player.is_alive():
        for puzzle in randomquzzle.draw_forest_puzzles():
            if not player.is_alive():
                break
            resolve_forest_answer(player, answer_random_puzzle(puzzle, choose))

    if player.is_alive():
        visit_guide(player)
    if player.is_alive():
        player.show_game_status()
    return player


def sub_water(player, choose=None):
    print("\n[Sub-scene · River]")
    type_print("The river splits around the stones into two streams: one swirling, barely moving; the other rushing and chattering.")

    choice = select("Which side will you drink from?", [
        ("1", "Take water from the still pool"),
        ("2", "Take water from the current"),
        ("3", "Don't drink; keep moving"),
    ], choose)

    if choice == "1":
        if roll(STILL_WATER_POISON_PC):
            type_print("The water is warm and tastes of rust. Before long, your stomach begins to churn.")
            player.change_san(-STILL_WATER_POISON_SAN, "Drinking unclean water")
            player.change_hp(-STILL_WATER_POISON_HP, "Poisoning")
        else:
            type_print("The water is surprisingly clear and sweet; your thirst is pushed down.")
            recover(player, "HP", 18, "Resting at the pool")
            recover(player, "SAN", STILL_WATER_SAN, "Quenching your thirst")
    elif choice == "2":
        if roll(FLOW_WATER_REFRESH_PC):
            type_print("The current washes over the back of your hand, and suddenly the fog in your head thins a little.")
            recover(player, "SAN", REFRESH_SAN, "Clear-headed and refreshed")
            player.reduce_san_loss_rate(SAN_LOSS_FACTOR)
            print(f"  [Status] From now on, your SAN loss will be {player.san_loss_rate:.0%} of the original amount")
        else:
            type_print("The water is cold and clean. You drink your fill.")
            recover(player, "SAN", FLOW_WATER_SAN, "Quenching your thirst")
    else:
        player.add_score(12, "Keeping your pace")
        type_print("You look at the water, turn, and keep walking.")


def puzzle_river(player, choose=None):
    print("\n[Puzzle · The Numbered Stones]")
    type_print("Five stones beside the river are marked 2, 3, 5, 8, and 13. Each number after the first two is the sum of the previous two.")
    type_print("A small chest rests beneath the sixth stone, which has no number.")

    choice = select("What number should be carved on the sixth stone?", [
        ("1", "18"),
        ("2", "20"),
        ("3", "21"),
    ], choose)

    resolve_river_answer(player, choice == "3")
    if player.is_alive():
        type_print("A WAVE symbol is carved into the sixth stone. You remember it.")


def resolve_river_answer(player, correct):
    if correct:
        type_print("A hidden compartment opens, revealing a handful of gold coins.")
        player.change_gold(RIVER_PUZZLE_COINS, "Solving the river stone puzzle")
        player.add_score(RIVER_PUZZLE_SCORE, "Completing the stone sequence")
    else:
        type_print("The chest remains locked. The sound of rushing water becomes unbearable.")
        player.change_san(-RIVER_PUZZLE_SAN, "Incorrect answer to the river puzzle")


def scene_river(player, choose=None):
    print("\n" + "=" * 46)
    print("Chapter 2 · The Raging River")
    print("=" * 46)
    print("||                         ||")
    print("||\\                       /||")
    print("|| \\_____________________/ ||")
    print("|| | | | | | | | | | | | | ||")
    print("||==#=#=#=#=#=#=#=#=#=#=#==||")
    print()
    print("~~~~~  ~~~~~~~  ~~~~~  ~~~~~")
    print("  ~~~~~~  ~~~~~~~~  ~~~~~~")
    print("~~~~~  ~~~~~~~~  ~~~~~~~~~")
    type_print("\nThe sound of water grows louder at the edge of the woods. On the riverbank lies a stone worn smooth by sitting.")
    player.resolve_delayed_effects()

    if player.is_alive():
        sub_water(player, choose)
    if player.is_alive():
        puzzle_river(player, choose)
    if player.is_alive():
        for puzzle in randomquzzle.draw_river_puzzles():
            if not player.is_alive():
                break
            resolve_river_answer(player, answer_random_puzzle(puzzle, choose))

    if player.is_alive():
        visit_shop(player)

    if player.is_alive():
        player.show_game_status()
    return player


def sub_torch(player, choose=None):
    print("\n[Sub-scene · The Corridor's Torches]")
    type_print("Torches are set into both sides of the corridor every few steps. The flames stand perfectly straight, without a breath of wind.")

    choice = select("What will you do?", [
        ("1", "Reach up and take down a torch"),
        ("2", "Don't touch them; feel your way along the dim light"),
    ], choose)

    if choice == "1":
        if roll(TORCH_TAKE_PC):
            type_print("The flame wavers in your hand but doesn't go out. The corridor brightens.")
            recover(player, "SAN", TORCH_SAN, "You have light in your hand")
            player.has_torch = True
            print(TORCH_ART)
            player.add_score(TORCH_SCORE, "Successfully took down a torch")
        else:
            type_print("The torch is heavier than you expected, and sparks splash across the back of your hand.")
            player.change_hp(-TORCH_BURN_HP, "Burned by the torch")
            player.change_san(-TORCH_BURN_SAN, "The pain makes your vision go white")
    else:
        type_print("You move along the wall, the darkness pressed against the back of your neck the whole way.")
        player.change_san(-TORCH_SKIP_SAN, "Making your way through the dark")


def sub_fountain(player, choose=None):
    print("\n[Sub-scene · The Fountain]")
    type_print("In the middle of the courtyard stands a fountain. The water is still running, as if someone has only just left.")

    choice = select("What will you do?", [
        ("1", "Cup some water and wash your face"),
        ("2", "Pass by without stopping"),
    ], choose)

    if choice == "1":
        type_print("The water is freezing. You look up and see your own face on the surface—older than you remember it.")
        recover(player, "SAN", FOUNTAIN_SAN, "Washing the dust from your face")
    else:
        recover(player, "HP", 10, "Conserving strength by the fountain")
        type_print("You walk around the fountain and go on.")


def puzzle_iron_door(player, choose=None):
    print("\n[Puzzle · The Three Ancient Symbols]")
    type_print("Three rotating rings lock the iron door. Their symbols are a TREE, a WAVE, and a FLAME.")
    type_print('An inscription reads: "Follow the journey that brought you here."')

    choice = select("Which order will open the door?", [
        ("1", "TREE - WAVE - FLAME"),
        ("2", "FLAME - TREE - WAVE"),
        ("3", "WAVE - FLAME - TREE"),
    ], choose)

    return resolve_door_answer(player, choice == "1")


def resolve_door_answer(player, correct):
    if correct:
        type_print("The rings click into place. The iron door slowly opens.")
        player.add_score(DOOR_PUZZLE_SCORE, "Solving the ancient door mechanism")
    else:
        type_print("The wrong combination triggers a trap. A stone spike grazes your arm.")
        player.change_hp(-DOOR_PUZZLE_HP, "Triggering the iron door trap")
        if player.is_alive():
            type_print("The damaged mechanism releases the door, but at a painful cost.")

    return player.is_alive()


def sub_basement(player, choose=None):
    print("\n[Sub-scene · The Basement]")
    type_print("The stone steps leading down are narrow and slippery, and there isn't a glimmer of light below.")

    type_print("The corridor ends at the stairs. From below comes the slow scrape of stone. You descend.")

    if player.has_torch:
        type_print("The torch lights up the steps. At the far end is an iron door, with a wooden crate set against the wall beside it.")
    else:
        type_print("You grope your way down in the dark. Your fingers brush the wall and find some carvings.")
        player.change_san(-BASEMENT_DARK_SAN, "Groping through pitch-black underground passages")
        if not player.is_alive():
            return

    explore_crate(player, choose)
    if not player.is_alive():
        return

    type_print("\nBeyond the crate, a stone sword scrapes against the far side of an iron door.")
    if not puzzle_iron_door(player, choose):
        return
    type_print("\nBeyond the first door, a bronze panel waits for one final answer.")
    puzzle = randomquzzle.draw_castle_puzzle()
    if resolve_door_answer(player, answer_random_puzzle(puzzle, choose)):
        sub_boss_room(player, choose)


def explore_crate(player, choose=None):
    choice = select("Coins rattle inside the crate. A wire runs beneath the lid. A clean bandage hangs outside.", [
        ("1", "Throw the lid open and reach for the hoard"),
        ("2", "Ease the lid up a finger's width and probe the latch"),
        ("3", "Leave the latch alone and dress your wounds with the bandage"),
    ], choose)
    if choice == "1":
        if roll(55):
            type_print("The wire snaps loose. Under a heap of coins lies a wrapped ration.")
            player.change_gold(CHEST_COINS, "Recovering the hoard")
            player.add_score(CHEST_SCORE, "Salvaging the crate")
            player.has_ration = True
            type_print("You tuck the ration into your coat for later.")
        else:
            type_print("The wire holds. The lid slams on your wrist and the hoard drops through a grate.")
            player.change_hp(-24, "Caught in the lid")
    elif choice == "2":
        if player.has_torch or roll(70):
            type_print("You spot the tripwire and fish a small purse through the gap.")
            player.change_gold(8, "Retrieving the purse")
            recover(player, "SAN", 8, "Steady hands")
            player.add_score(8, "Working around the trap")
        else:
            type_print("The wire twangs in the dark. You pull away unharmed, heart racing.")
            player.change_san(-CHEST_SAN, "Startled by the latch")
    else:
        type_print("You leave the coins and bind your scratches before facing the lord of the castle.")
        recover(player, "HP", 18, "Using the bandage")


def sub_boss_room(player, choose=None):
    print("\n[Sub-scene · The Stone Hall Behind the Iron Door]")
    type_print("Beyond the door is a very tall stone hall. Treasure is piled at the far end like a small mountain.")
    type_print("A faceless stone statue stands before the treasure, a stone sword dragging from its hand.")
    type_print("Its face has been chiseled away too—exactly like the one in the forest.")
    if player.has_medal:
        type_print("\nThe medal on your chest grows warm. The statue touches a hollow in its chest the very same shape.")

    player.mark_boss_reached()
    type_print("\nThe statue raises its head. The lord of the castle has been waiting for you.")


def scene_castle(player, choose=None):
    print("\n" + "=" * 46)
    print("Chapter 3 · The Lost Castle")
    print("=" * 46)
    print()
    print("   |-|             |-|")
    print("   | |      /\\     | |")
    print("   | |     /  \\    | |")
    print("   | |____|____|___| |")
    print("   |                 |")
    print("   | []     __    [] |")
    print("   |       /  \\      |")
    print("   |      |    |     |")
    print("___|______|____|_____|___")
    print()
    print("The forgotten castle stands before you.")
    type_print("\nThe castle gate stands open, as if left that way especially for you. Inside, a corridor has been wiped very clean.")
    player.resolve_delayed_effects()

    if player.is_alive():
        sub_torch(player, choose)
    if player.is_alive():
        type_print("\nA FLAME symbol is carved into the corridor wall. You remember it.")
        sub_fountain(player, choose)
    if player.is_alive():
        sub_basement(player, choose)

    if player.is_alive():
        player.show_game_status()
    return player


def run_scenes(player, choose=None):
    for scene in (scene_forest, scene_river, scene_castle):
        if not player.is_alive():
            break
        scene(player, choose)

    return player


if __name__ == "__main__":
    player = Player()
    player.naming()
    run_scenes(player)
