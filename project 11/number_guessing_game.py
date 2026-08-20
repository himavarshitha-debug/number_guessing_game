import random

def number_guessing_game():
    print("===================================")
    print("       NUMBER GUESSING GAME")
    print("===================================")

    secret_number = random.randint(1, 100)
    attempts = 0

    print("I have selected a number between 1 and 100.")
    print("Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                attempts -= 1

            elif guess < secret_number:
                print("Too low! Try again.")

            elif guess > secret_number:
                print("Too high! Try again.")

            else:
                print("\nCongratulations!")
                print("You guessed the correct number.")
                print("Number of attempts:", attempts)
                break

        except ValueError:
            print("Invalid input! Please enter a number.")


if __name__ == "__main__":
    number_guessing_game()