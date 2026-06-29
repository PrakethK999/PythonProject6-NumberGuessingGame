import random
from art import logo
should_continue = True
chances = 0
number = random.randint(1, 100)

#defining function for game
def game(chances_local):
    global should_continue
    while not chances_local == 0:
        try:
            user_guess = int(input("Make a guess: "))
        except ValueError:
            print("Please enter a valid number")
            continue
        if user_guess < number:
            print("Your guess is too low")
            chances_local -= 1
            print(f"You have {chances_local} attempts to guess the number")
            continue
        elif user_guess > number:
            print("Your guess is too high")
            chances_local -= 1
            print(f"You have {chances_local} attempts to guess the number")
            continue
        elif user_guess == number:
            print("You guessed the number!")
            should_continue = False
            break
    if chances_local == 0:
        print(f"You lost! The number was {number}")
        should_continue = False


#while loop for game
while should_continue:
    print(logo)
    print("Welcome to Number Guessing Game")
    print("I am thinking of a number between 1 and 10")
    level_difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")
    if level_difficulty == "easy":
        chances = 10
        print("You have 10 attempts to guess the number")
        game(chances)
    if level_difficulty == "hard":
        chances = 5
        print("You have 5 attempts to guess the number")
        game(chances)