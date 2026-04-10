import random

def number_guessing_game():
    print("🎯 Welcome to Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100...\n")

    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("Too low! 📉\n")
            elif guess > number:
                print("Too high! 📈\n")
            else:
                print(f"🎉 Correct! You guessed it in {attempts} attempts!")
                break

        except ValueError:
            print("Please enter a valid number!\n")


def main():
    while True:
        number_guessing_game()

        play_again = input("\nPlay again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing! 👋")
            break


if __name__ == "__main__":
    main()