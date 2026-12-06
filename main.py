
import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

attempts = 0

print("=" * 35)
print("       NUMBER GUESSING GAME")
print("=" * 35)

print("\nI have selected a number between 1 and 100.")
print("Try to guess the correct number!\n")

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")

        elif guess < secret_number:
            print("Too Low! Try again.\n")

        elif guess > secret_number:
            print("Too High! Try again.\n")

        else:
            print("\nCongratulations! You guessed it!")
            print("The correct number was:", secret_number)
            print("Total attempts:", attempts)
            break

    except ValueError:
        print("Invalid input! Please enter a valid number.\n")
