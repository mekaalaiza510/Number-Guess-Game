import math
import random
best_score = math.inf
play = True
plays = 0
total_guesses = 0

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

    play = input("Play again? (yes/no): ").strip().lower()
    if play in ("yes", "y"):
        play = True
    else:
        play = False

average_score = total_guesses / plays if plays > 0 else 0
print("Thanks for playing!\n")
print(f"Total plays: {plays}\n")
print(f"Best score: {best_score}\n")
print(f"Average score: {average_score:.2f}\n")
print("Program terminated.\n")