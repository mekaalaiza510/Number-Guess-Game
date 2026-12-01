import json
import math
import os
import random
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "game_stats.json")

DEFAULT_PROFILE = {
    "best_score": math.inf,
    "plays": 0,
    "total_guesses": 0
}

try:
    with open(FILE_NAME, "r") as file:
        all_stats = json.load(file)
except FileNotFoundError:
    all_stats = {}
except json.JSONDecodeError:
    print("Error: game_stats.json is corrupted! Please fix the file before playing.")
    sys.exit()

if not isinstance(all_stats, dict):
    all_stats = {}

file_updated = False

for player in list(all_stats.keys()):
    data = all_stats[player]
    if not isinstance(data, dict):
        all_stats[player] = DEFAULT_PROFILE.copy()
        file_updated = True
    else:
        for key, fallback in DEFAULT_PROFILE.items():
            val = data.get(key)
            if isinstance(val, bool) or not isinstance(val, (int, float)):
                data[key] = fallback
                file_updated = True

if file_updated:
    with open(FILE_NAME, "w") as file:
        json.dump(all_stats, file, indent=4)

user_name = input("Enter your username: ").strip().lower()
while not user_name:
    user_name = input("Username cannot be empty. Enter your username: ").strip().lower()

if user_name not in all_stats:
    all_stats[user_name] = DEFAULT_PROFILE.copy()
    print(f"\nWelcome, {user_name}! Creating a new profile.\n")
else:
    print(f"\nWelcome back, {user_name}!\n")

best_score = all_stats[user_name]["best_score"]
plays = all_stats[user_name]["plays"]
total_guesses = all_stats[user_name]["total_guesses"]
play = True

while play == True:
    number = random.randint(0, 100)
    plays += 1
    guess = None
    guess_count = 0

    print("\nNumber Guess Game:\n")

    while guess != number:
        try:
            guess = float(input("Guess a number from 0 to 100: "))
            if guess < 0 or guess > 100:
                print("Please enter a number between 0 and 100.\n")
                continue
            guess = round(guess)
            guess_count += 1
            total_guesses += 1
        except ValueError:
            print("Please enter a valid integer (decimals/floats get rounded.)\n")
            continue

        if guess < number:
            print("Your guess is too low.\n")
        elif guess > number:
            print("Your guess is too high.\n")
        elif guess == number:
            print("Congratulations! You guessed the correct number.\n")

    print(f"Game Over. The correct number was: {number}\n")

    if guess_count == 1:
        print(f"You took {guess_count} guess.\n")
    else:
        print(f"You took {guess_count} guesses.\n")

    if guess_count < best_score:
        best_score = guess_count
        if best_score == 1:
            print(f"New best score: {best_score} guess!\n")
        else:
            print(f"New best score: {best_score} guesses!\n")
    else:
        if best_score == 1:
            print(f"Best score: {best_score} guess.\n")
        else:
            print(f"Best score: {best_score} guesses.\n")

    all_stats[user_name]["best_score"] = best_score
    all_stats[user_name]["plays"] = plays
    all_stats[user_name]["total_guesses"] = total_guesses
    with open(FILE_NAME, "w") as file:
        json.dump(all_stats, file, indent=4)

    play = input("Play again? (yes/no): ").strip().lower()
    if play in ("yes", "y"):
        play = True
    else:
        play = False

average_score = total_guesses / plays if plays > 0 else 0
print(f"Thanks for playing, {user_name}!\n")
print(f"Total plays: {plays}\n")
print(f"Best score: {best_score}\n")
print(f"Average score: {average_score:.2f}\n")

print("--- Leaderboard (Best Score) ---")
leaderboard = sorted(all_stats.items(), key=lambda item: item[1]["best_score"])
for rank, (player, data) in enumerate(leaderboard, start=1):
    if data["best_score"] != math.inf:
        player_avg = data["total_guesses"] / data["plays"] if data["plays"] > 0 else 0
        print(f"{rank}. {player} - Best: {data['best_score']} | Avg: {player_avg:.2f} | Plays: {data['plays']}")
print("--------------------------------\n")

print("Program terminated.\n")