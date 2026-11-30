import math
import random
number = round(random.randint(0, 100))
guess = -1

print("\nNumber Guess Game:\n")

while guess != number:
    guess = round(float(input("Guess a number from 0 to 100: ")))
    if guess < 0:
        print("Number must be greater than or equal to 0.\n")
    elif guess < number:
        print("Your guess is too low.\n")
    elif guess > 100:
        print("Number must be less than or equal to 100.\n")
    elif guess > number:
        print("Your guess is too high.\n")
    elif guess == number:
        print("Congratulations! You guessed the correct number.\n")

print("Game Over. The correct number was:", number, "\n")
print("Thank you for playing the Number Guess Game!")
print("To play again, please restart the program.\n")