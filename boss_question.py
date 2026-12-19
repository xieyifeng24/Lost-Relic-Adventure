MATH = (
    ("fare", "Three travelers each pay 4 coins for the ferry. They hand over 20 coins. How much change is due?",
     ("8", "12", "16", "6"), 12, "hp"),
    ("planks", "The bridge planks read 2, 5, 9, 14. Each gap grows by one. What comes next?",
     ("20", "18", "19", "21"), 12, "hp"),
    ("bells", "A bell strikes four times in six seconds, from first sound to last. At the same pace, how long do seven strikes take?",
     ("12 seconds", "10 seconds", "14 seconds", "9 seconds"), 12, "hp"),
    ("purse", "I gave away half my coins, then spent 3 more. I have 5 left. How many did I start with?",
     ("16", "13", "10", "8"), 13, "hp"),
    ("clock", "The castle clock is 15 minutes fast. It shows 12:05. What time is it really?",
     ("11:50", "12:20", "11:45", "12:00"), 11, "hp"),
    ("tiles", "A floor has 4 rows of 5 tiles. A rug covers 6 whole tiles. How many tiles can you still see?",
     ("14", "15", "16", "12"), 11, "hp"),
)

LITERATURE = (
    ("pause", "Finish the line with the word that rhymes: 'The candle burns, the stars are bright. The last coach leaves the town at ___.'",
     ("Night", "Dawn", "Noon", "Dusk"), 11, "hp"),
    ("moonlight", "Finish the couplet: 'The wolf begins his lonely tune. Above the pines, a silver ___.' What lights the sky and rhymes with tune?",
     ("Moon", "Star", "Cloud", "Sun"), 12, "hp"),
    ("home", "A sailor writes: 'I miss the crooked gate, the kitchen smoke, the dog asleep beside my chair.' Which feeling fits best?",
     ("Homesickness", "Envy", "Pride", "Relief"), 12, "hp"),
    ("rain", "The innkeeper says, 'Lovely weather!' as rain pours through a hole in his roof. Which word best describes his tone?",
     ("Sarcastic", "Sincere", "Grateful", "Hopeful"), 11, "hp"),
    ("last_page", "The final page reads, 'And so the little boat sailed home.' Which word tells you this is a return journey?",
     ("Home", "Boat", "Sailed", "Little"), 11, "hp"),
    ("lullaby", "A mother sings beside a cradle. Her finest reward is an audience that falls asleep. What kind of song is she singing?",
     ("Lullaby", "March", "Anthem", "Sea shanty"), 10, "san"),
)

BRAIN_TEASERS = (
    ("race", "You pass the runner in second place. Nobody else moves past you. Where are you now?",
     ("Second", "First", "Third", "Last"), 11, "hp"),
    ("map", "I show roads nobody can walk on and rivers that never get you wet. You folded me up before leaving home. What am I?",
     ("A map", "A bridge", "A compass", "A letter"), 11, "hp"),
    ("months", "In an ordinary year, how many months have at least 28 days?",
     ("12", "1", "2", "11"), 12, "hp"),
    ("stamp", "I travel around the world without leaving the corner of an envelope. What am I?",
     ("A stamp", "A ship", "A compass", "A suitcase"), 11, "hp"),
    ("stage", "In the play I died before the final scene. A moment later I stood up and bowed. Who am I?",
     ("Actor", "Ghost", "Director", "Spectator"), 10, "san"),
    ("silent_knight", "At dusk a KNIGHT takes off his first letter. What time of day is left?",
     ("Night", "Knight", "Dusk", "Light"), 11, "hp"),
)

RIDDLES_BY_CLUE = (
    ("writer", "I have a spine but no bones. Open me and a stranger can tell you a story long after they are gone. What am I?",
     ("Book", "Scroll", "Quill", "Bookmark"), 10, "san"),
    ("ink", "My river is black, my banks are the edges of a page. I flow from the tip of a pen. What am I?",
     ("Ink", "Wax", "Charcoal", "Chalk"), 10, "san"),
    ("secret", "The court jester whispers, 'I can keep it, and I can tell it. Once everyone knows it, it is gone.' What is it?",
     ("Secret", "Shadow", "Name", "Riddle"), 12, "hp"),
    ("echo_hall", "I called into the empty hall, 'Who goes there?' Someone asked me exactly the same thing in my own voice. What did I hear?",
     ("Echo", "Whisper", "Thunder", "Footsteps"), 12, "hp"),
    ("mask", "At the ball, a silk fox covered my face. At midnight I untied its ribbons and everyone knew me. What did I take off?",
     ("Mask", "Cape", "Crown", "Veil"), 12, "hp"),
    ("envelope", "I carried your invitation all the way to your door. You tore me open to hear what someone else had to say. What am I?",
     ("Envelope", "Stamp", "Postcard", "Ribbon"), 12, "hp"),
)

PUZZLES = MATH + LITERATURE + BRAIN_TEASERS + RIDDLES_BY_CLUE

SECRETS = (
    ("coat", "What color does the lord of the castle wear to his birthday banquet?", ("Red", "Blue", "Gold", "Green"), 12, "hp",
     "I laid out three coats for his birthday banquet. He picked the red one, just like every year."),
    ("pet", "Which animal did the lord of the castle choose as the castle's mascot?", ("Duck", "Owl", "Frog", "Cat"), 11, "hp",
     "I made a tiny crown for the castle's mascot. The duck wore it for ten seconds before diving into the pond."),
    ("soup", "What does the lord of the castle use instead of a spoon to stir his soup?", ("Key", "Fork", "Coin", "Feather"), 10, "hp",
     "I watched him stir his soup with a brass key. 'It unlocks the flavor,' he told me."),
    ("dance", "Which dance does the lord of the castle practice at midnight?", ("Waltz", "Tango", "Polka", "Jig"), 12, "hp",
     "At midnight I saw him practicing the waltz in the ballroom. His partner was a broom."),
    ("pillow", "What fruit does the lord of the castle keep under his pillow for good luck?", ("Pear", "Apple", "Plum", "Peach"), 11, "hp",
     "I once found a pear under his pillow. He made me put it back for good luck."),
    ("nickname", "What name did the lord of the castle give the moon?", ("Mabel", "Hazel", "Clara", "Iris"), 10, "hp",
     "He calls the moon Mabel. Every night he opens the tower window to wish her sweet dreams."),
)

RIDDLES = list(PUZZLES) + [entry[:5] for entry in SECRETS]
CLUES = {entry[0]: entry[5] for entry in SECRETS}
SECRET_IDS = set(CLUES)
