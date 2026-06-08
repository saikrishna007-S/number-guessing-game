import random
import os

# Load high score from file
if os.path.exists("highscore.txt"):
    with open("highscore.txt", "r") as file:
        try:
            high_score = int(file.read())
        except ValueError:
            high_score = 0
else:
    high_score = 0

print("===== NUMBER GUESSING GAME =====")

while True:

    print("\nSelect Difficulty:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-500, 5 attempts)")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        max_number = 50
        max_attempts = 10
        score = 50

    elif choice == "2":
        max_number = 100
        max_attempts = 7
        score = 100

    elif choice == "3":
        max_number = 500
        max_attempts = 5
        score = 200

    else:
        print("Invalid choice. Medium difficulty selected.")
        max_number = 100
        max_attempts = 7
        score = 100

    secret_number = random.randint(1, max_number)

    print(f"\nI have selected a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts to guess it.")

    attempts = 0
    guessed = False

    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            if guess == secret_number:
                guessed = True
                print("\nCorrect!")
                print(f"You guessed the number in {attempts} attempts.")
                break

            elif guess < secret_number:
                print("Too low!")

            else:
                print("Too high!")

            difference = abs(secret_number - guess)

            if difference <= 5:
                print("Hint: Very close!")

            score -= 10

            remaining = max_attempts - attempts
            print(f"Attempts remaining: {remaining}")

        except ValueError:
            print("Please enter a valid number.")

    if guessed:

        score = max(score, 0)

        print(f"\nYour Score: {score}")

        if score > high_score:
            high_score = score

            with open("highscore.txt", "w") as file:
                file.write(str(high_score))

            print("New High Score!")

    else:
        print("\nGame Over!")
        print(f"The correct number was {secret_number}")

    print(f"High Score: {high_score}")

    play_again = input("\nPlay Again? (yes/no): ").strip().lower()

    if play_again != "yes":
        print("\nThank you for playing!")
        break
