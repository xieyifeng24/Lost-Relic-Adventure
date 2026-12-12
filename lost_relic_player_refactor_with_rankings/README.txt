Lost Relic Adventure — Player-method refactor

Files:
- main.py
- player.py
- scenes.py
- boss.py
- guide.py
- merchant.py
- utils.py

Run:
    python main.py

Main refactor:
- Player now owns HP/SAN changes, gold, score, inventory checks, delayed effects,
  clue storage, SAN-loss modifiers, and boss-room progress.
- scenes.py, boss.py, guide.py, merchant.py, and main.py call Player methods
  instead of directly changing player state.
- utils.py remains a general-purpose text output helper.

Notes:
- All seven modules compile and import successfully.
- Interactive gameplay has not been fully play-tested end-to-end.
