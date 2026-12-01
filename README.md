# Number Guess Game

A command-line Python number guessing game featuring multi-user profiles, persistent JSON save data, automatic profile recovery, and a local leaderboard.

## Features

- **Smart Input Validation:** Safely handles non-numeric text, rounds decimal inputs to the nearest integer, and enforces bounds between `0` and `100`.
- **Multi-User Profiles:** Prompts for a username on launch so multiple players on the same device can track their own stats independently.
- **Persistent JSON Storage:** Automatically creates a local `game_stats.json` file in the same directory as `main.py` to save best scores, total plays, and total guesses across sessions.
- **Self-Healing Save System:** Automatically migrates older profiles to include new default keys and repairs missing or corrupted profile fields without wiping other players' data.
- **Multi-Player Leaderboard:** Ranks all local players from lowest (best) guess count to highest at the end of a session, including average guesses and total plays.

## How to Run

1. Make sure you have **Python 3** installed on your computer.
2. Clone this repository or download `main.py`:
   ```bash
   git clone https://github.com
   cd Number-Guess-Game
   ```
3. Run the game:
   ```bash
   python3 main.py
   ```
4. Enter a username when prompted and guess a number from **0 to 100**.

## Save Data (`game_stats.json`)

- No save file is included in this repository—`game_stats.json` is generated automatically the first time you play.
- If you manually edit `game_stats.json` and introduce a syntax error, the program will alert you and exit safely so your existing data isn't overwritten.
