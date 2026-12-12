import random

class Puzzle:
    def __init__(self, title, prompt, choices, correct_choice):
        self.title = title
        self.prompt = prompt
        self.choices = choices
        self.correct_choice = correct_choice
        self.display_text = f"\n[Puzzle · {self.title}]\n{self.prompt}"

FOREST_PUZZLES = (
    Puzzle(
        "A Split in the Bark",
        "Rain has stopped, yet drops still hang in the air. Turn your back to the low sun and a colored arch appears ahead.\nWhich emblem would preserve what you saw?",
        ("A waterfall", "A rainbow", "A sundial"),
        "2",
    ),
    Puzzle(
        "Tracks Under the Pine",
        "A hare print cuts into a fox print. A fresh leaf covers half the hare print. Which arrived first?",
        ("The leaf", "The hare", "The fox"),
        "3",
    ),
    Puzzle(
        "The Ranger's Compass",
        "You face north, turn right twice, then turn left once. Which direction are you facing?",
        ("East", "South", "West"),
        "1",
    ),
    Puzzle(
        "The Nesting Boxes",
        "A feather lies in a tin inside a sack. At the oak you take out the tin, empty it into the sack, and leave the empty tin behind.\nYou carry the sack to camp. Where is the feather?",
        ("In the tin at the oak", "Loose in the sack at camp", "Loose beside the oak"),
        "2",
    ),
    Puzzle(
        "The Hollow Trunk",
        "I have rings you can count, a heart that never beats, and bark without a voice. What am I?",
        ("A bell", "A hound", "A tree"),
        "3",
    ),
    Puzzle(
        "The Last Dry Match",
        "A candle, a lantern and a bundle of dry twigs lie beside you. You have one ordinary unlit match and no other flame.\nWhat must you light first?",
        ("The match", "The candle", "The twigs"),
        "1",
    ),
    Puzzle(
        "The Seed Pouches",
        "Three sealed pouches hold 2, 4 and 7 seeds. You must plant exactly 9 seeds using whole pouches. Which pair do you take?",
        ("2 and 4", "2 and 7", "4 and 7"),
        "2",
    ),
    Puzzle(
        "The Missing Footstep",
        "A scout marks each fork in a repeating order: claw, wing, hoof. The first fork bears a claw. What marks the eighth?",
        ("Hoof", "Claw", "Wing"),
        "3",
    ),
    Puzzle(
        "A Word in the Leaves",
        "Cross one letter out of STONE without moving the others. Which word for a musical sound can you leave?",
        ("TONE", "NOTE", "TUNE"),
        "1",
    ),
    Puzzle(
        "The Silent Lookout",
        "Only one trail is dry. The birch trail is flooded. The oak trail is wetter than the birch trail. Which trail should you take?",
        ("Birch", "Pine", "Oak"),
        "2",
    ),
)


RIVER_PUZZLES = (
    Puzzle(
        "The Ferry Fare",
        "One crossing costs three coins per passenger. A group pays with a ten-coin piece and gets one coin back.\nHow many passengers crossed?",
        ("Two", "Four", "Three"),
        "3",
    ),
    Puzzle(
        "A Boat's Reflection",
        "The water is perfectly still. A yellow pennant flies above a blue pennant on the same mast.\nIn their reflection, which pennant appears farther below the waterline?",
        ("Yellow", "Blue", "Both equally far"),
        "1",
    ),
    Puzzle(
        "The Tide Bell",
        "The bell rings at noon and then every four minutes. How many times does it ring from noon through 12:12, counting both ends?",
        ("Three", "Four", "Five"),
        "2",
    ),
    Puzzle(
        "The Boatman's Knot",
        "A rope has five knots, spaced two feet apart. How far is it from the first knot to the last?",
        ("Ten feet", "Six feet", "Eight feet"),
        "3",
    ),
    Puzzle(
        "The Island Path",
        "Three paths leave the landing. The mill path takes five minutes to camp.\nThe weir path takes two minutes to the ford and four more to camp. The ferry reaches camp in one minute but leaves in five.\nWhich route gets you there first?",
        ("The mill path", "The weir path", "The ferry"),
        "1",
    ),
    Puzzle(
        "The Smudged Manifest",
        "A crate is marked REEDS. The boatman says to read its letters backward to find the release word. What do you say?",
        ("DEERS", "SDEER", "SREED"),
        "2",
    ),
    Puzzle(
        "The Waterwheel",
        "A wheel has four buckets, A, B, C, D. They pass the spout in that order, repeating. A has just passed.\nWhich bucket passes after three more clicks, one bucket per click?",
        ("B", "C", "D"),
        "3",
    ),
    Puzzle(
        "The Missing Pebble",
        "The stones read 3, 6, 12, a blank, then 48. Each number doubles the one before it. What fills the blank?",
        ("24", "18", "36"),
        "1",
    ),
    Puzzle(
        "The Leaking Pail",
        "A pail starts empty. Each trip you scoop in four cups, then exactly one cup leaks out. How much is in it after three trips?",
        ("Twelve cups", "Nine cups", "Six cups"),
        "2",
    ),
    Puzzle(
        "The Ferryman's Witness",
        "Red clay covers the north bank and grey clay the south. On a boat floor you find grey footprints partly covered by red ones.\nThe floor was clean before these two boardings. On which bank did the more recent boarding happen?",
        ("On the grey bank", "On the riverbed", "On the north bank"),
        "3",
    ),
)


CASTLE_PUZZLES = (
    Puzzle(
        "The Bellmaker's Key",
        "A keyhole bears a bell with no tongue. Three loose pieces lie beneath it.\nWhich piece would strike the inside of a swinging bell?",
        ("A hinge", "A clapper", "A winding spring"),
        "2",
    ),
    Puzzle(
        "The Unbroken Seal",
        "The vault was sealed at dusk. A strand of hair was trapped under the wax and is still there.\nWhich event must have happened no later than the sealing?",
        ("The bell rang", "The vault was reopened", "The hair reached the seal"),
        "3",
    ),
    Puzzle(
        "The Gallery of Hands",
        "A painted hand points up. The frame turns a quarter turn clockwise, then half a turn counterclockwise.\nWhere does the hand point?",
        ("Left", "Right", "Down"),
        "1",
    ),
    Puzzle(
        "The Narrow Counterweight",
        "A gate needs exactly ten pounds on its pan. A fixed stone already supplies four. Which two loose weights complete the balance?",
        ("Two and five", "One and five", "Three and four"),
        "2",
    ),
    Puzzle(
        "The Scribe's Cipher",
        "Each letter on the lock was written one place later in the alphabet. Its face reads LFZ. Move each letter back one place.\nWhich word opens it?",
        ("LED", "JEX", "KEY"),
        "3",
    ),
    Puzzle(
        "The Castle Lord's Memory",
        "The outer door opened to three marks in journey order. Which mark lay between the tree and the flame?",
        ("The wave", "The crown", "The thorn"),
        "1",
    ),
    Puzzle(
        "The Clock Without Hands",
        "A clock sounds three strokes. There are exactly two seconds between consecutive strokes.\nHow long from the first stroke to the last?",
        ("Six seconds", "Four seconds", "Two seconds"),
        "2",
    ),
    Puzzle(
        "The Stained Glass",
        "Three glass panes stand side by side. A note says the blue pane touches both others, and the green pane lies left of the red.\nMoonlight passes through the pane just left of red. What color is the light?",
        ("Green", "Red", "Blue"),
        "3",
    ),
    Puzzle(
        "The Locksmith's Drawers",
        "Exactly one drawer holds a key. The upper drawer is empty.\nA note inside the middle drawer truthfully says 'The key is below me.' Which drawer holds it?",
        ("Bottom", "Middle", "Top"),
        "1",
    ),
    Puzzle(
        "The Candle Keeper",
        "Three candles burn at the same steady rate.\nThe first was lit at dusk, the second an hour later, and the third has never been lit. They started equally tall.\nWhich is now shortest?",
        ("The second", "The first", "The third"),
        "2",
    ),
)

def draw_forest_puzzles():
    return random.sample(FOREST_PUZZLES, 2)

def draw_river_puzzles():
    return random.sample(RIVER_PUZZLES, 3)

def draw_castle_puzzle():
    return random.choice(CASTLE_PUZZLES)
