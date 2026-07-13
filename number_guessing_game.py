import random

# Variable to store the best score
best_score = None


# ----------------------------
# Select Difficulty
# ----------------------------
def choose_difficulty():
    print("\n===== Select Difficulty =====")
    print("1. Easy (1 - 10)")
    print("2. Medium (1 - 50)")
    print("3. Hard (1 - 100)")

    while True:
        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            return 10
        elif choice == "2":
            return 50
        elif choice == "3":
            return 100
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


# ----------------------------
# Play Game
# ----------------------------
def play_game():
    global best_score

    max_number = choose_difficulty()

    secret_number = random.randint(1, max_number)
    attempts = 0

    print(f"\nI have chosen a number between 1 and {max_number}.")
    print("Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too Low! Try again.")

            elif guess > secret_number:
                print("Too High! Try again.")

            else:
                print("\nCongratulations!")
                print("You guessed the correct number.")
                print("Attempts:", attempts)

                if best_score is None or attempts < best_score:
                    best_score = attempts
                    print("New Best Score!")

                print("Best Score:", best_score)
                break

        except ValueError:
            print("Please enter a valid number.")


# ----------------------------
# Main Program
# ----------------------------
def main():

    print("===============================")
    print("    NUMBER GUESSING GAME")
    print("===============================")

    while True:
        play_game()

        replay = input("\nDo you want to play again? (yes/no): ").lower()

        if replay != "yes":
            print("\nThank you for playing!")
            if best_score is not None:
                print("Your Best Score:", best_score)
            break


if __name__ == "__main__":
    main()