import random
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


def optional_riddle(title, opening, options, *, answer, explanation, choose=None):
    print(f"\n[Extra Riddle · {title}]")
    type_print(opening)
    choice = select("Choose your answer:", [*options, ("0", "Continue")], choose)
    if choice == "0":
        return
    type_print("That's right." if choice == answer else "That answer doesn't fit.")
    type_print(explanation)


STATUE_HP = 10
STATUE_SAN = 3
STATUE_SCORE = 20
STATUE_SKIP_SAN = 1

BLUE_BERRY_HP = 5
YELLOW_BERRY_SAN = 2
YELLOW_BERRY_HP_LATER = 10
PURPLE_BERRY_HP = 15
PURPLE_BERRY_SAN = 2

STILL_WATER_POISON_PC = 40
STILL_WATER_POISON_SAN = 2
STILL_WATER_POISON_HP = 15
STILL_WATER_SAN = 1
FLOW_WATER_REFRESH_PC = 30
REFRESH_SAN = 3
SAN_LOSS_FACTOR = 0.5
FLOW_WATER_SAN = 1

TORCH_TAKE_PC = 75
TORCH_SAN = 2
TORCH_SCORE = 15
TORCH_BURN_HP = 10
TORCH_BURN_SAN = 1
TORCH_SKIP_SAN = 2

FOUNTAIN_SAN = 2
BASEMENT_DARK_SAN = 3
CHEST_COINS = 30
CHEST_SCORE = 25
CHEST_SAN = 1


FOREST_PUZZLE_SCORE = 20
FOREST_PUZZLE_SAN = 1
RIVER_PUZZLE_COINS = 15
RIVER_PUZZLE_SCORE = 20
RIVER_PUZZLE_SAN = 2
DOOR_PUZZLE_SCORE = 30
DOOR_PUZZLE_HP = 10


def sub_statue(player, choose=None):
    print("\n[Sub-scene · The Statue in the Thorns]")
    type_print("A broken stone statue kneels in the thorn bush, its face chiseled away.")
    type_print("You can't make out what it holds in its hands—unless you reach into the thorns.")

    choice = select("What will you do?", [
        ("1", "Grit your teeth, tear through the thorns, and approach to worship"),
        ("2", "You want to, but you're afraid of getting hurt—take the long way around"),
    ], choose)

    if choice == "1":
        type_print("The thorns cut your forearm. You kneel and press your forehead to the cold stone.")
        player.change_hp(-STATUE_HP, "Tearing through the thorns")
        if not player.is_alive():
            return
        player.change_san(STATUE_SAN, "Worshipping the statue")
        player.add_item("Dust-covered medal")
        player.add_score(STATUE_SCORE, "Completed the worship before the statue")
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
        player.change_hp(BLUE_BERRY_HP, "Eating the blue berries")
    elif choice == "2":
        type_print("So sweet it's as if someone placed a candy on your tongue.")
        player.change_san(YELLOW_BERRY_SAN, "Eating the yellow berries")
        player.queue_effect("hp", -YELLOW_BERRY_HP_LATER, "Diarrhea caused by the wild berries")
        type_print("  ...Something, it seems, is going to happen before long.")
    elif choice == "3":
        type_print("The moment you bite down, your throat starts to burn. You steady yourself against the tree trunk and see your hands trembling.")
        player.change_hp(-PURPLE_BERRY_HP, "Eating the purple berries, and a fever sets in")
        player.change_san(-PURPLE_BERRY_SAN, "Eating the purple berries, your mind grows clouded")
    else:
        type_print("You pull your outstretched hand back. A very soft sound comes from deep in the woods.")


def puzzle_forest(player, choose=None):
    print("\n[Puzzle · The Whispering Stone]")
    type_print("A standing stone leans over the path. You brush away the wet leaves to read it.")
    type_print(
        '"I drink through buried feet.\n'
        'I hold a green roof over your head.\n'
        'In autumn I lay that roof across your path. What am I?"'
    )

    choice = select("Choose your answer:", [
        ("1", "A king"),
        ("2", "A tree"),
        ("3", "A river"),
    ], choose)

    if choice == "2":
        type_print("The stone glows softly. You have solved its riddle.")
        player.add_score(FOREST_PUZZLE_SCORE, "Solving the forest riddle")
    else:
        type_print("A hollow whisper echoes through the trees. Your head begins to ache.")
        player.change_san(-FOREST_PUZZLE_SAN, "Incorrect answer to the forest riddle")

    if player.is_alive():
        type_print("A tree drinks through its roots and sheds its leaves onto the path.")
        type_print("A TREE symbol is carved beneath the riddle. You remember it.")


def puzzle_forest_dew(choose=None):
    optional_riddle(
        "Drops Without Rain",
        "A brass plaque beside the path is wet, although the sky is clear. A tiny castle gate is etched in its corner.\n"
        '"I turn the tips of leaves into strings of water beads.\n'
        'I come after a clear night with no rain.\n'
        'When the sun warms the path, I disappear. What am I?"',
        [("1", "Dew"), ("2", "Fog"), ("3", "Sap")],
        answer="1",
        explanation="Dew forms on cool leaves overnight. You wipe the plaque clean and find a note "
                    "from the castle's road keeper asking travelers to follow the little gate marks.",
        choose=choose,
    )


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
    type_print("The daytime forest is so quiet that not a single bird calls.\nThe fallen leaves lie thick; stepping on them feels like stepping on someone's breathing.")
    player.resolve_delayed_effects()

    if player.is_alive():
        sub_statue(player, choose)
    if player.is_alive():
        sub_berries(player, choose)
    if player.is_alive():
        puzzle_forest(player, choose)
    if player.is_alive():
        puzzle_forest_dew(choose)
        visit_guide(player)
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
            player.change_san(STILL_WATER_SAN, "Quenching your thirst")
    elif choice == "2":
        if roll(FLOW_WATER_REFRESH_PC):
            type_print("The current washes over the back of your hand, and suddenly the fog in your head thins a little.")
            player.change_san(REFRESH_SAN, "Clear-headed and refreshed")
            rate = player.reduce_san_loss_rate(SAN_LOSS_FACTOR)
            print(f"  [Status] From now on, your SAN loss will be {rate:.0%} of the original amount")
        else:
            type_print("The water is cold and clean. You drink your fill.")
            player.change_san(FLOW_WATER_SAN, "Quenching your thirst")
    else:
        type_print("You look at the water, turn, and keep walking.")


def puzzle_river(player, choose=None):
    print("\n[Puzzle · The Numbered Stones]")
    type_print("Following the bank downstream, you pass five stones marked 2, 3, 5, 8, and 13.")
    type_print("A small chest is wedged beneath a sixth stone. Its number has worn away, but the words below it remain.")
    type_print(
        '"The two stones just upstream each lend me their count.\n'
        'Add their marks and you will know my name. What number am I?"'
    )

    choice = select("What number should be carved on the sixth stone?", [
        ("1", "18"),
        ("2", "20"),
        ("3", "21"),
    ], choose)

    if choice == "3":
        type_print("A hidden compartment opens, revealing a handful of gold coins.")
        player.change_gold(RIVER_PUZZLE_COINS, "Solving the river stone puzzle")
        player.add_score(RIVER_PUZZLE_SCORE, "Completing the stone sequence")
    else:
        type_print("The chest remains locked. The sound of rushing water becomes unbearable.")
        player.change_san(-RIVER_PUZZLE_SAN, "Incorrect answer to the river puzzle")

    if player.is_alive():
        type_print("The two stones nearest the blank are marked 8 and 13. Their sum is 21.")
        type_print("A WAVE symbol is carved into the sixth stone. You remember it.")


def puzzle_river_eddy(choose=None):
    optional_riddle(
        "The Leaf That Came Back",
        "Just below the numbered stones, a leaf goes around a rock and comes back to the same spot. "
        "A post beside the water bears a tiny castle gate.\n"
        '"I take a leaf on a journey that ends where it began.\n'
        'The river carries on downstream. The leaf is still here. What am I?"',
        [("1", "A waterfall"), ("2", "An eddy"), ("3", "The main current")],
        answer="2",
        explanation="An eddy forms where water curls behind the rock. It carries the leaf in a circle. "
                    "The gate mark is beside the road keeper's faded warning about the turning water.",
        choose=choose,
    )


def sub_npc(player, choose=None):
    visit_guide(player)

    if player.is_alive():
        visit_shop(player)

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
    type_print("The sound of water grows louder at the edge of the woods. On the riverbank lies a stone worn smooth by sitting.")
    player.resolve_delayed_effects()

    if player.is_alive():
        sub_water(player, choose)
    if player.is_alive():
        puzzle_river(player, choose)
    if player.is_alive():
        puzzle_river_eddy(choose)
        sub_npc(player, choose)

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
            player.change_san(TORCH_SAN, "You have light in your hand")
            player.add_item("Torch")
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
        player.change_san(FOUNTAIN_SAN, "Washing the dust from your face")
    else:
        type_print("You walk around the fountain and go on.")


def puzzle_castle_hinge(choose=None):
    optional_riddle(
        "The Door's Pin",
        "Your fingers find a tiny gate scratched into the iron. The mark grows warm, "
        "and a whisper comes from the door.\n"
        '"Push the door and my joint turns, though I stay fixed to the wall.\n'
        'Take out my pin and the door sags. What am I?"',
        [("1", "A keyhole"), ("2", "A latch"), ("3", "A hinge")],
        answer="3",
        explanation="A hinge lets the door swing while the frame stays still. You trace the gate mark "
                    "on its plate. The same road keeper who marked the path worked on this door.",
        choose=choose,
    )


def puzzle_iron_door(player, choose=None):
    print("\n[Puzzle · The Three Ancient Symbols]")
    type_print("Three rotating rings lock the iron door.")
    type_print("Their symbols are a TREE, a WAVE, and a FLAME.")
    type_print(
        'The inscription reads: "First, leaves whispered beneath your boots.\n'
        'Then, white water broke against stone.\n'
        'Last, light danced on the castle walls. Set the rings in the order you met them."'
    )

    choice = select("Which order will open the door?", [
        ("1", "TREE - WAVE - FLAME"),
        ("2", "FLAME - TREE - WAVE"),
        ("3", "WAVE - FLAME - TREE"),
    ], choose)

    if choice == "1":
        type_print("The rings click into place. The iron door slowly opens.")
        player.add_score(DOOR_PUZZLE_SCORE, "Solving the ancient door mechanism")
    else:
        type_print("The wrong combination triggers a trap. A stone spike grazes your arm.")
        player.change_hp(-DOOR_PUZZLE_HP, "Triggering the iron door trap")
        if player.is_alive():
            type_print("The damaged mechanism releases the door, but at a painful cost.")

    if player.is_alive():
        type_print("The symbols follow your journey from forest to river to the torchlit castle.")

    return player.is_alive()


def sub_basement(player, choose=None):
    print("\n[Sub-scene · The Basement]")
    type_print("The stone steps leading down are narrow and slippery, and there isn't a glimmer of light below.")

    choice = select("Will you go down?", [
        ("1", "Go down and take a look"),
        ("2", "Stay up here"),
    ], choose)

    if choice == "2":
        type_print("You pull your foot back from the first step.")
        return

    if player.has_item("Torch"):
        type_print("The torch lights up the steps. At the far end is an iron door, with a wooden crate set against the wall beside it.")
    else:
        type_print("You grope your way down in the dark. Your fingers brush the wall and find some carvings.")
        player.change_san(-BASEMENT_DARK_SAN, "Groping through pitch-black underground passages")
        if not player.is_alive():
            return

    choice = select("There is a wooden crate by the wall.", [
        ("1", "Open it"),
        ("2", "Don't touch it"),
    ], choose)

    if choice == "1":
        type_print("Inside the crate are dozens of old gold coins, and a badge engraved with an unfamiliar name.")
        player.change_gold(CHEST_COINS, "Opening the wooden crate in the basement")
        player.add_score(CHEST_SCORE, "Finding the basement's treasure")
        player.change_san(-CHEST_SAN, "A strand of hair is pressed beneath the crate")
        if not player.is_alive():
            return
    else:
        type_print("You don't touch the crate.")

    choice = select("Behind the iron door at the far end, something very heavy is moving.", [
        ("1", "Push the iron door open"),
        ("2", "Go back the way you came"),
    ], choose)

    if choice == "1":
        puzzle_castle_hinge(choose)
        if puzzle_iron_door(player, choose):
            sub_boss_room(player, choose)
    else:
        type_print("You retreat to the stairs. In the darkness behind you, something shifts very slightly.")


def sub_boss_room(player, choose=None):
    print("\n[Sub-scene · The Stone Hall Behind the Iron Door]")
    type_print("Beyond the door is a very tall stone hall. Treasure is piled at the far end like a small mountain.")
    type_print("A faceless stone statue stands before the treasure, a stone sword dragging from its hand.")
    type_print("Its face has been chiseled away too—exactly like the one in the forest.")
    player.mark_boss_reached()
    print("[The guardian awaits your answer.]")


def scene_castle(player, choose=None):
    print("\n" + "=" * 46)
    print("Chapter 3 · The Lost Castle")
    print("=" * 46)
    print("CHAPTER III — THE LOST CASTLE")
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
    type_print("The castle gate stands open, as if left that way especially for you. Inside, a corridor has been wiped very clean.")
    player.resolve_delayed_effects()

    if player.is_alive():
        sub_torch(player, choose)
    if player.is_alive():
        type_print("A FLAME symbol is carved into the corridor wall. You remember it.")
        sub_fountain(player, choose)
    if player.is_alive():
        visit_shop(player)
    if player.is_alive():
        sub_basement(player, choose)

    player.show_game_status()
    return player


def run_scenes(player, choose=None):
    for scene in (scene_forest, scene_river, scene_castle):
        if not player.is_alive():
            break
        scene(player, choose)

    if not player.is_alive():
        type_print("\nGAME OVER — Your adventure has ended.")
    else:
        print("\nEnd of the current scene module.")
    return player


if __name__ == "__main__":
    player = Player()
    player.naming()
    run_scenes(player)
