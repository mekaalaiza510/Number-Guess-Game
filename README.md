# Number Guess Game

A command-line Python guessing game where you try to find the secret number in as few guesses as possible, complete with player profiles, saved stats, and a local leaderboard.

## Features

- **Multi-Player Profiles:** Enter your username when the game starts to track your own personal stats separately from other players on the same computer.
- **Saved Progress:** Automatically remembers your best score, total games played, and average guesses every time you come back.
- **Local Leaderboard:** Compares all players on your device at the end of a session, ranked from fewest guesses to most.
- **Forgiving Controls:** Accepts decimals (automatically rounding them to the nearest whole number) and won't penalize you if you accidentally type invalid text or an out-of-range number.

## How to Play

1. Make sure **Python 3** is installed on your computer.
2. Download or clone this repository and run the game:
   ```bash
   python3 main.py
   ```
3. Type in a **username** to load your profile (or create a new one automatically).
4. Guess a whole number between **0 and 100**.
5. Use the **"too low"** and **"too high"** hints to narrow down the secret number in as few tries as possible.
6. After winning, choose whether to play another round or quit to view your session stats and the overall leaderboard.
