# Number Guessing Game
import random

print("=== Guess the Number Game ===")
number = random.randint(1, 100)
guess = 0

while guess != number:
    guess = int(input("Guess a number between 1-100: "))
    
    if guess < number:
        print("Too low! Try again")
    elif guess > number:
        print("Too high! Try again")
    else:
        print("Congratulations! You guessed it!")
