# Number Guessing Game
# Guess a random number between 1 and 100.
# You have 10 attempts to guess correctly.

import random

print("Welcome to Number Guessing Game!")

while True:
    number = random.randint(1, 100)  # Generate random number
    attempts = 0
    max_attempts = 10

    print("\nGuess a number between 1 and 100.")
    print("You have 10 attempts.")

    while attempts < max_attempts:
        guess = int(input("Enter your guess: "))
        attempts += 1  # Increase attempt count

        if guess < number:
            print("Too Low! Try Again.")

        elif guess > number:
            print("Too High! Try Again.")

        else:
            print("\nCongratulations! You won!")
            print("Correct Number:", number)
            print("Attempts:", attempts)
            break

    else:
        print("\nGame Over! You used all attempts.")
        print("The correct number was:", number)

    # Ask user to play again
    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thank you for playing!")
        break

#comments
#random-- Generate random number
# Variables--	Store number and attempts
# input()--	Get user guess
# while loop-- Repeat the game
# if-elif-else-- Check the guess
# break-- Stop when user 
# max_attempts = 10	---Limits guesses to 10
# attempts += 1	--Counts each guess
# while attempts < max_attempts	--Controls attempts
# else	--Displays game-over message
# play_again --Asks to restart
# break	--Ends the game


