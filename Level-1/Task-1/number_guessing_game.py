
import random


def display_welcome():
    print("\n" + "=" * 40)
    print("       NUMBER GUESSING GAME")
    print("=" * 40)
    print("Welcome! Try to guess the secret number.")
    print("Choose a difficulty level and start playing!")


def choose_difficulty():
    print("\nSelect Difficulty:")
    print("1. Easy   (1-10, 5 attempts)")
    print("2. Medium (1-50, 7 attempts)")
    print("3. Hard   (1-100, 10 attempts)")

    while True:
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            return 10, 5, "Easy"
        elif choice == "2":
            return 50, 7, "Medium"
        elif choice == "3":
            return 100, 10, "Hard"
        else:
            print("Invalid choice! Please select 1, 2, or 3.")


def play_game():
    max_number, max_attempts, difficulty = choose_difficulty()

    secret_number = random.randint(1, max_number)
    attempts = 0

    print(f"\nDifficulty: {difficulty}")
    print(f"I'm thinking of a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts. Good luck!")

    while attempts < max_attempts:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > max_number:
                print(f"Please enter a number between 1 and {max_number}.")
                continue

            attempts += 1

            if guess == secret_number:
                print("\nCongratulations! You guessed correctly!")
                print(f"You found the number in {attempts} attempt(s).")
                return True, attempts

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            else:
                print("Too high! Try a lower number.")

            print(f"Attempts remaining: {max_attempts - attempts}")

        except ValueError:
            print("Invalid input! Please enter a valid whole number.")

    print("\nGame over! You've used all your attempts.")
    print(f"The secret number was {secret_number}.")
    return False, attempts


def main():
    display_welcome()

    games_played = 0
    games_won = 0

    while True:
        won, attempts = play_game()

        games_played += 1

        if won:
            games_won += 1

        print("\n" + "-" * 40)
        print("             GAME SUMMARY")
        print("-" * 40)
        print(f"Games played: {games_played}")
        print(f"Games won: {games_won}")
        print(f"Games lost: {games_played - games_won}")

        replay = input("\nWould you like to play again? (yes/no): ").strip().lower()

        if replay not in ("yes", "y"):
            break

    print("\nThanks for playing!")
    print(f"Final score: {games_won}/{games_played} games won.")
    print("See you next time!")


if __name__ == "__main__":
    main()
