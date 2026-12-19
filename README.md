# Lost Relic Adventure

A mysterious letter arrives at your door with a map to a forgotten castle. To recover the Lost Relic, you must cross the forest, navigate the river, and defeat the Castle Lord in a battle of riddles. Every choice affects what you bring to the final encounter, from the strength of your attacks to the secrets you know about your opponent.

## Start the game

Run `main.py` directly or enter `python3 main.py` in the terminal from the project directory.

`demo.py` is a shortened version for classroom presentations only.

## Project structure

| File | Responsibility |
| --- | --- |
| [main.py](main.py) | Main menu, opening story, game flow, inventory access, and endings |
| [player.py](player.py) | Character stats, equipment, delayed effects, scoring, and ranking storage |
| [scenes.py](scenes.py) | Region progression, event outcomes, probability checks, and fixed puzzles |
| [randomquzzle.py](randomquzzle.py) | Regional puzzle banks and random selection |
| [guide.py](guide.py) | Clue selection and purchases |
| [merchant.py](merchant.py) | Shop inventory, prices, and transactions |
| [boss.py](boss.py) | Battle rounds, damage, counterattacks, and protection effects |
| [boss_question.py](boss_question.py) | Battle questions, base values, counterattack types, and secret clues |
| [utils.py](utils.py) | Typewriter text effect and medal artwork |

## Game progression

| Stage | Sequence of events |
| --- | --- |
| Opening | Select **1. Start Game** → read the letter → name your character → review your stats |
| [Forest](#1-forest) | Statue → wild berries → 3 puzzles → mysterious guide |
| [River](#2-river) | Delayed effects → water source → 4 puzzles → merchant |
| [Castle](#3-castle) | Torch → fountain → basement → treasure chest → 2 door puzzles |
| [Castle Lord](#4-castle-lord) | Answer riddles → reduce the lord’s HP to zero → recover the relic |
| [Results](#endings-and-rankings) | View your ending → return to the main menu |

Enter the number beside a choice and press Enter. At the main menu, select `2` to view rankings or `3` to exit. Each new game starts with a fresh character. Progress cannot be saved mid-game.

## Character and survival

**Keep both HP and SAN above zero.** Injuries weaken your defense, while loss of sanity reduces the damage you deal. Recovering either resource can change the outcome of your next encounter.

| Attribute | Starting value | Role |
| --- | ---: | --- |
| Health (HP) | 100 | Determines survival and scales physical defense |
| Sanity (SAN) | 100 | Determines survival and scales attack power |
| Attack | 10 | Adds damage to every correct answer in the final battle |
| Defense | 5 | Reduces incoming physical damage |
| Gold | 15 | Pays for clues and supplies. Each unspent coin adds one point at victory |
| Score | 0 | Tracks points earned during exploration and combat. Cannot fall below zero |

### Damage and recovery

HP and SAN are capped at 100. The game recalculates attack and defense using current values, rounding each result down.

```text
Effective attack  = floor((base attack  + weapon bonus) × (0.5 + SAN / 200))
Effective defense = floor((base defense + armor and shield bonuses) × (0.5 + HP / 200))
Physical HP loss  = max(1, incoming damage − effective defense)
```

For example, approaching the statue at full health deals 21 physical damage. Your starting defense absorbs 5, leaving you with **84 HP**. Your effective defense then drops to 4, so the next hit costs more.

- **Physical damage** in the tables below is listed before defense. An unblocked hit always costs at least 1 HP. Direct HP costs from items bypass defense and the cloak.
- **SAN loss** is listed before any reduction from the river. The game applies the reduction and rounds the result using Python’s `round()`.
- **Excess recovery** earns 1 point for every 3 unused HP or SAN restored by a scene event. Each recovery is counted separately. A bandage worth 18 HP earns 6 points at full health. Inventory items grant no overflow points.

## Exploration puzzles

Each region opens its puzzle sequence with a fixed challenge, followed by a random selection from its own bank of 10 puzzles. Questions drawn within a region do not repeat. Choose one of three numbered answers. A wrong answer carries a penalty, but you can continue if you survive.

| Region | Fixed challenge | Random puzzles | Per correct answer | Per wrong answer |
| --- | --- | ---: | --- | --- |
| Forest | The Whispering Stone | 2 | +5 gold, +20 points | −10 SAN |
| River | The Numbered Stones | 3 | +9 gold, +20 points | −12 SAN |
| Castle | The Three Ancient Symbols | 1 | +30 points | 21 physical damage |

Solving all nine puzzles earns **200 points and 51 gold** before the final battle.

## 1. Forest

### The statue and the berries

| Event | Choice | Outcome |
| --- | --- | --- |
| Statue | 1. Push through the thorns and worship | Take 21 physical damage. If you survive, gain 5 gold, 20 points, and a medal that can protect you in the final battle |
| Statue | 2. Take the long way around | Lose 14 SAN |
| Berries | 1. Blue | Restore 13 HP |
| Berries | 2. Yellow | Gain 12 points and restore 12 HP. Take 16 physical damage upon entering the river area |
| Berries | 3. Purple | Take 16 physical damage and lose 6 SAN. If you survive, gain +3 base attack for the rest of the game |
| Berries | 4. Leave them untouched | Gain 6 points |

### The mysterious guide

After the three forest puzzles, the guide offers six unique clues about the Castle Lord. Enter `1` to buy a random clue for **5 gold** or `0` to leave. You can keep buying until you run out of gold or exhaust the available clues.

Read each clue when it appears. You cannot review it in the inventory. If you buy at least one clue, the game places one matching question within the first five rounds of the final battle. Buying more clues gives you more information, but only one matching question is guaranteed an early appearance. Secret questions can appear even if you buy nothing.

## 2. River

### Choosing a water source

Any delayed damage from the yellow berries takes effect **before** you choose whether to drink.

| Choice | Outcome |
| --- | --- |
| 1. Drink from the still pool | **65%** chance to restore 18 HP and 20 SAN. **35%** chance of poisoning, costing 9 SAN followed by 23 physical damage |
| 2. Drink from the current | **70%** chance to restore 7 SAN. **30%** chance to restore 10 SAN and reduce all subsequent SAN losses by 25% |
| 3. Keep moving | Gain 12 points |

### The merchant

The shop opens after the four river puzzles. Enter an item number to buy it, then choose `y` to use or equip it immediately or `n` to keep it in your inventory. Each item is available once. Enter `0` to leave.

| No. | Inventory name | Gold | Effect |
| ---: | --- | ---: | --- |
| 1 | `food` | 5 | Restore 15 HP |
| 2 | `painkiller` | 12 | Restore 30 HP and lose 8 SAN |
| 3 | `wine` | 5 | Restore 15 SAN and lose 3 HP directly |
| 4 | `cigarettes` | 12 | Restore 30 SAN and lose 8 HP directly |
| 5 | `dagger` | 10 | +2 attack while equipped |
| 6 | `longsword` | 24 | +5 attack while equipped |
| 7 | `shield` | 10 | +2 defense while equipped |
| 8 | `armor` | 24 | +5 defense while equipped |
| 9 | `cloak` | 20 | Block the next physical hit after activation. SAN loss still applies |

**Equipment.** The dagger and longsword share one weapon slot. Switching weapons returns the previous one to your inventory. The shield and armor can be worn together for a combined +7 defense.

**Consumables.** If the attribute an item would restore is already full, the item stays in your inventory. Side effects can end your run, so check both HP and SAN before using an item.

**Timing.** Equip defensive gear at the shop to benefit from it in the castle. An active cloak can be spent on a trap. To reserve it for the Castle Lord, keep it in your inventory until the battle.

## 3. Castle

### Torch and fountain

| Event | Choice | Outcome |
| --- | --- | --- |
| Torch | 1. Take a torch | **80%** chance to obtain a torch, restore 6 SAN, and earn 15 points. **20%** chance to suffer 22 physical damage and lose 6 SAN |
| Torch | 2. Leave it alone | Lose 5 SAN |
| Fountain | 1. Wash your face | Restore 18 SAN |
| Fountain | 2. Walk past | Restore 10 HP |

### Basement and treasure chest

Entering the basement without a torch costs **12 SAN**, even if you already took damage trying to get one. A torch also reveals the chest’s mechanism, making the second approach safe.

| Choice | Success | Failure |
| --- | --- | --- |
| 1. Throw the lid open | **55%** · Gain 30 gold, 25 points, and one `food` | **45%** · Take 24 physical damage |
| 2. Probe the latch | **100% with a torch, 70% without** · Gain 8 gold, restore 8 SAN, and earn 8 points | **30% without a torch** · Lose 8 SAN |
| 3. Use the bandage | Always restore up to 18 HP | No risk |

The iron door tests your memory of the journey, then presents one random puzzle. Each wrong answer triggers a separate trap. Survive both challenges to enter the lord’s chamber.

## 4. Castle Lord

The Castle Lord begins with **200 HP**. Five stone rings protect his heart. One ring comes loose each round, even when you answer incorrectly. During the first four rounds, his HP cannot drop below 1. **Round five is the earliest possible victory.**

### Battle controls

- Enter `A`–`D` or `1`–`4` to answer. Letters are case-insensitive.
- Enter `/bag` to open your inventory. Type the exact lowercase item name from the merchant table to use or equip it, or press Enter to return.
- Using an item returns you to the same question without spending a turn. You may reopen the bag more than once per round.

### Round resolution

The battle uses a shuffled deck of 30 questions covering mathematics, literature, brain teasers, riddles, and six secrets about the lord. Answer choices are shuffled each time. When the deck runs out, it is reshuffled.

Each question has a base value from 10 to 13 and a predetermined counterattack type.

| Result | Score | Combat effect |
| --- | ---: | --- |
| Correct answer | +10 | Deal the question’s base value plus your effective attack |
| Wrong answer, physical counterattack | −5 | Take physical damage equal to the base value plus 7, then lose 8 SAN from shock |
| Wrong answer, mental counterattack | −5 | Lose SAN equal to the base value plus 14. Defense does not apply |

For a question worth 12, a character at starting stats deals **22 damage** on a correct answer. An unprotected physical counterattack costs **14 HP and 8 SAN**. Both attack and defense will be lower on the next turn.

### Cloak and medal priority

| Situation | Protection used | What you lose |
| --- | --- | --- |
| Physical counterattack with an active cloak | The cloak blocks the hit. Any medal is preserved | Shock still costs 8 SAN before reductions |
| Physical counterattack with a medal and no active cloak | The medal breaks | No HP or SAN |
| Mental counterattack with a medal | The medal breaks. Any active cloak is preserved | No HP or SAN |
| Mental counterattack with only a cloak | The cloak stays active | The full mental penalty, subject to any river reduction |

Neither protection prevents the score penalty. A wrong answer deducts up to 5 points, stopping at zero.

## Endings and rankings

| Ending | Condition |
| --- | --- |
| **Bleeding Out** | HP reaches zero |
| **Lost in Madness** | SAN reaches zero |
| **Victory** | Defeat the Castle Lord while both HP and SAN remain above zero |

**Final score = accumulated points + remaining gold.** A player who finishes with 320 points and 17 gold earns a final score of 337. Remaining HP and SAN appear in the results but award no additional points.

Only victories are recorded. The game appends the player’s name, final score, HP, SAN, gold, and completion time to `score.txt` in UTF-8 CSV format. Select **2. Rankings** from the main menu to see the ten highest scores. Multiple victories under the same name appear as separate entries.
