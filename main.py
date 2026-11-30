import random
play = True

while play == True:
    number = round(random.randint(0, 100))
    guess = None

    print("\nNumber Guess Game:\n")

    while guess != number:
        try:
            guess = round(float(input("Guess a number from 0 to 100: ")))
        except:
            print("Please enter a valid value/integer (Decimals get rounded.)\n")
            continue

        if guess < 0:
            print("Number must be greater than or equal to 0.\n")
        elif guess > 100:
            print("Number must be less than or equal to 100.\n")
        elif guess < number:
            print("Your guess is too low.\n")
        elif guess > number:
            print("Your guess is too high.\n")
        elif guess == number:
            print("Congratulations! You guessed the correct number.\n")

    print(f"Game Over. The correct number was: {number}\n")
    print("Thank you for playing the Number Guess Game!\n")

    play = input("Play again? (yes/no): \n").strip().lower()
    if play == "yes":
        play = True
    else:
        play = False

print("Thanks for playing!\n")

print("Program terminated.\n")