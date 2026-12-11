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


def prepare_player(player):
    if not hasattr(player, "score"):
        player.score = 0
    if not hasattr(player, "delayed_effects"):
        player.delayed_effects = []
    if not hasattr(player, "san_loss_rate"):
        player.san_loss_rate = 1.0


def is_alive(player):

    return player.HP > 1 and player.San > 1


def add_hp(player, amount, reason=""):
    if is_alive(player):
        before = player.HP
        player.control_hp(amount)
        print(f"  [HP {player.HP - before:+}] {reason}")


def lose_hp(player, amount, reason=""):

    add_hp(player, -amount, reason)


def add_san(player, amount, reason=""):
    if is_alive(player):
        before = player.San
        player.control_san(amount)
        print(f"  [SAN {player.San - before:+}] {reason}")


def lose_san(player, amount, reason=""):
    prepare_player(player)
    add_san(player, -round(amount * player.san_loss_rate), reason)


def add_coins(player, amount, reason=""):
    if is_alive(player) and player.manage_gold(amount):
        print(f"  [Gold {amount:+}] {reason}")


def add_score(player, amount, reason=""):
    prepare_player(player)
    if is_alive(player):
        player.score = max(0, player.score + amount)
        print(f"  [Score {amount:+}] {reason}")


def has_item(player, item):
    return item in player.inventory


def queue_effect(player, stat, amount, reason):
    prepare_player(player)
    player.delayed_effects.append((stat, amount, reason))


def resolve_delayed(player):
    prepare_player(player)
    effects = player.delayed_effects[:]
    player.delayed_effects.clear()
    if effects:
        type_print("\n-- Earlier events begin to take effect --")
    for stat, amount, reason in effects:
        if not is_alive(player):
            break
        if stat == "hp":
            add_hp(player, amount, reason)
        elif stat == "san":
            if amount < 0:
                lose_san(player, -amount, reason)
            else:
                add_san(player, amount, reason)
        elif stat == "coins":
            add_coins(player, amount, reason)
        elif stat == "score":
            add_score(player, amount, reason)


def show_status(player):
    prepare_player(player)
    print(f"[Status] HP {player.HP}/{player.MAX_HP} | "
          f"SAN {player.San}/{player.MAX_SAN} | "
          f"Gold {player.Gold} | Score {player.score}")
    print("Inventory:", ", ".join(player.inventory) or "Empty")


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
        lose_hp(player, STATUE_HP, "Tearing through the thorns")
        if not is_alive(player):
            return
        add_san(player, STATUE_SAN, "Worshipping the statue")
        player.add_item("Dust-covered medal")
        add_score(player, STATUE_SCORE, "Completed the worship before the statue")
        type_print("A dust-covered medal drops from the statue's palm, and you pin it to your chest.")
    else:
        type_print("You walk around the thorn bush. Long after you leave, you still feel someone watching you.")
        lose_san(player, STATUE_SKIP_SAN, "The thought of the statue won't leave you")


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
        add_hp(player, BLUE_BERRY_HP, "Eating the blue berries")
    elif choice == "2":
        type_print("So sweet it's as if someone placed a candy on your tongue.")
        add_san(player, YELLOW_BERRY_SAN, "Eating the yellow berries")
        queue_effect(player, "hp", -YELLOW_BERRY_HP_LATER, "Diarrhea caused by the wild berries")
        type_print("  ...Something, it seems, is going to happen before long.")
    elif choice == "3":
        type_print("The moment you bite down, your throat starts to burn. You steady yourself against the tree trunk and see your hands trembling.")
        lose_hp(player, PURPLE_BERRY_HP, "Eating the purple berries, and a fever sets in")
        lose_san(player, PURPLE_BERRY_SAN, "Eating the purple berries, your mind grows clouded")
    else:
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

    if choice == "2":
        type_print("The stone glows softly. You have solved its riddle.")
        add_score(player, FOREST_PUZZLE_SCORE, "Solving the forest riddle")
    else:
        type_print("A hollow whisper echoes through the trees. Your head begins to ache.")
        lose_san(player, FOREST_PUZZLE_SAN, "Incorrect answer to the forest riddle")

    type_print("A TREE symbol is carved beneath the riddle. You remember it.")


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
    resolve_delayed(player)

    if is_alive(player):
        sub_statue(player, choose)
    if is_alive(player):
        sub_berries(player, choose)
    if is_alive(player):
        puzzle_forest(player, choose)
    if is_alive(player):
        visit_guide(player)
    show_status(player)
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
            lose_san(player, STILL_WATER_POISON_SAN, "Drinking unclean water")
            lose_hp(player, STILL_WATER_POISON_HP, "Poisoning")
        else:
            type_print("The water is surprisingly clear and sweet; your thirst is pushed down.")
            add_san(player, STILL_WATER_SAN, "Quenching your thirst")
    elif choice == "2":
        if roll(FLOW_WATER_REFRESH_PC):
            type_print("The current washes over the back of your hand, and suddenly the fog in your head thins a little.")
            add_san(player, REFRESH_SAN, "Clear-headed and refreshed")
            prepare_player(player)
            player.san_loss_rate *= SAN_LOSS_FACTOR
            print(f"  [Status] From now on, your SAN loss will be {player.san_loss_rate:.0%} of the original amount")
        else:
            type_print("The water is cold and clean. You drink your fill.")
            add_san(player, FLOW_WATER_SAN, "Quenching your thirst")
    else:
        type_print("You look at the water, turn, and keep walking.")


def puzzle_river(player, choose=None):
    print("\n[Puzzle · The Numbered Stones]")
    type_print("Five stones beside the river are marked 2, 3, 5, 8, and 13.")
    type_print("Each number after the first two is the sum of the previous two.")
    type_print("A small chest rests beneath the sixth stone, which has no number.")

    choice = select("What number should be carved on the sixth stone?", [
        ("1", "18"),
        ("2", "20"),
        ("3", "21"),
    ], choose)

    if choice == "3":
        type_print("A hidden compartment opens, revealing a handful of gold coins.")
        add_coins(player, RIVER_PUZZLE_COINS, "Solving the river stone puzzle")
        add_score(player, RIVER_PUZZLE_SCORE, "Completing the stone sequence")
    else:
        type_print("The chest remains locked. The sound of rushing water becomes unbearable.")
        lose_san(player, RIVER_PUZZLE_SAN, "Incorrect answer to the river puzzle")

    type_print("A WAVE symbol is carved into the sixth stone. You remember it.")

def sub_npc(player, choose=None):
    visit_guide(player)

    if is_alive(player):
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
    resolve_delayed(player)

    if is_alive(player):
        sub_water(player, choose)
    if is_alive(player):
        puzzle_river(player, choose)
    if is_alive(player):
        sub_npc(player, choose)

    show_status(player)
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
            add_san(player, TORCH_SAN, "You have light in your hand")
            player.add_item("Torch")
            add_score(player, TORCH_SCORE, "Successfully took down a torch")
        else:
            type_print("The torch is heavier than you expected, and sparks splash across the back of your hand.")
            lose_hp(player, TORCH_BURN_HP, "Burned by the torch")
            lose_san(player, TORCH_BURN_SAN, "The pain makes your vision go white")
    else:
        type_print("You move along the wall, the darkness pressed against the back of your neck the whole way.")
        lose_san(player, TORCH_SKIP_SAN, "Making your way through the dark")


def sub_fountain(player, choose=None):
    print("\n[Sub-scene · The Fountain]")
    type_print("In the middle of the courtyard stands a fountain. The water is still running, as if someone has only just left.")

    choice = select("What will you do?", [
        ("1", "Cup some water and wash your face"),
        ("2", "Pass by without stopping"),
    ], choose)

    if choice == "1":
        type_print("The water is freezing. You look up and see your own face on the surface—older than you remember it.")
        add_san(player, FOUNTAIN_SAN, "Washing the dust from your face")
    else:
        type_print("You walk around the fountain and go on.")


def puzzle_iron_door(player, choose=None):
    print("\n[Puzzle · The Three Ancient Symbols]")
    type_print("Three rotating rings lock the iron door.")
    type_print("Their symbols are a TREE, a WAVE, and a FLAME.")
    type_print('An inscription reads: "Follow the journey that brought you here."')

    choice = select("Which order will open the door?", [
        ("1", "TREE - WAVE - FLAME"),
        ("2", "FLAME - TREE - WAVE"),
        ("3", "WAVE - FLAME - TREE"),
    ], choose)

    if choice == "1":
        type_print("The rings click into place. The iron door slowly opens.")
        add_score(player, DOOR_PUZZLE_SCORE, "Solving the ancient door mechanism")
    else:
        type_print("The wrong combination triggers a trap. A stone spike grazes your arm.")
        lose_hp(player, DOOR_PUZZLE_HP, "Triggering the iron door trap")
        if is_alive(player):
            type_print("The damaged mechanism releases the door, but at a painful cost.")

    return is_alive(player)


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

    if has_item(player, "Torch"):
        type_print("The torch lights up the steps. At the far end is an iron door, with a wooden crate set against the wall beside it.")
    else:
        type_print("You grope your way down in the dark. Your fingers brush the wall and find some carvings.")
        lose_san(player, BASEMENT_DARK_SAN, "Groping through pitch-black underground passages")
        if not is_alive(player):
            return

    choice = select("There is a wooden crate by the wall.", [
        ("1", "Open it"),
        ("2", "Don't touch it"),
    ], choose)

    if choice == "1":
        type_print("Inside the crate are dozens of old gold coins, and a badge engraved with an unfamiliar name.")
        add_coins(player, CHEST_COINS, "Opening the wooden crate in the basement")
        add_score(player, CHEST_SCORE, "Finding the basement's treasure")
        lose_san(player, CHEST_SAN, "A strand of hair is pressed beneath the crate")
        if not is_alive(player):
            return
    else:
        type_print("You don't touch the crate.")

    choice = select("Behind the iron door at the far end, something very heavy is moving.", [
        ("1", "Push the iron door open"),
        ("2", "Go back the way you came"),
    ], choose)

    if choice == "1":
        if puzzle_iron_door(player, choose):
            sub_boss_room(player, choose)
    else:
        type_print("You retreat to the stairs. In the darkness behind you, something shifts very slightly.")


def sub_boss_room(player, choose=None):
    print("\n[Sub-scene · The Stone Hall Behind the Iron Door]")
    type_print("Beyond the door is a very tall stone hall. Treasure is piled at the far end like a small mountain.")
    type_print("A faceless stone statue stands before the treasure, a stone sword dragging from its hand.")
    type_print("Its face has been chiseled away too—exactly like the one in the forest.")


    print("[Boss combat is under development.]")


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
    resolve_delayed(player)

    if is_alive(player):
        sub_torch(player, choose)
    if is_alive(player):
        type_print("A FLAME symbol is carved into the corridor wall. You remember it.")
        sub_fountain(player, choose)
    if is_alive(player):
        visit_shop(player)
    if is_alive(player):
        sub_basement(player, choose)

    show_status(player)
    return player


def run_scenes(player, choose=None):
    prepare_player(player)
    for scene in (scene_forest, scene_river, scene_castle):
        if not is_alive(player):
            break
        scene(player, choose)

    if not is_alive(player):
        type_print("\nGAME OVER — Your adventure has ended.")
    else:
        print("\nEnd of the current scene module.")
    return player


if __name__ == "__main__":
    player = Player()
    player.naming()
    run_scenes(player)
