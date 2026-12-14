import random

def display_welcome_message() -> None:
    print("Welcome to the Number Guessing Game")
    print("I'm thinking of a number between 1 and 100.")
    print("You have chances to guess.")
    print()

def select_difficulty() -> int:
    print("Please select the difficulty level:")
    print("1. Easy (10 chances)")
    print("2. Medium (5 chances)")
    print("3. Hard (3 chances)")
    while True:
        print()
        difficulty = input("Enter your choice: ")

        try:
            int_difficulty = int(difficulty)
            if int_difficulty == 1:
                difficulty = "Easy"
                break
            elif int_difficulty == 2:
                difficulty = "Medium"
                break
            elif int_difficulty == 3:
                difficulty = "Hard"
                break

            print("Error: Please only select a valid difficulty")
        except ValueError:
            print("Error: Please input a number")

    print()
    print(f"Great! You have selected the Medium difficulty level.")
    print("Let's start the game")
    print()

    return 10 // int_difficulty

def guessing() -> int:
    while True:
        raw_guess = input("Enter your guess: ")
        try:
            guess = int(raw_guess)
            return guess
        except ValueError:
            print("Error: Please input a number")
            print()

def run() -> None:
    display_welcome_message()
    chances = select_difficulty()
    number = random.randint(0, 100) + 1

    attempts = 0
    while attempts < chances:
        guess = guessing()
        if guess == number:
            print(f"Congratulations! You guessed the correct number in {attempts} attempts.")
            break
        elif guess > number:
            print(f"Incorrect! The number is less than {guess}.")
        elif guess < number:
            print(f"Incorrect! The number is greater than {guess}.")

        attempts += 1
        print()
