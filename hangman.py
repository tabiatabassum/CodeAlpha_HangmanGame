
import os
import random
import sys

WORDS = ["python", "network", "laptop", "keyboard", "software"]
MAX_WRONG_GUESSES = 6
WIDTH = 54

# Terminal colors
CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

USE_COLOR = sys.stdout.isatty()

if os.name == "nt" and USE_COLOR:
    os.system("")


def colored(text, color):
    return color + text + RESET if USE_COLOR else text


def show_header():
    if USE_COLOR:
        print("\033[2J\033[H", end="")

    print(colored("=" * WIDTH, CYAN))
    print(colored("H A N G M A N".center(WIDTH), CYAN))
    print("CodeAlpha | Python Internship".center(WIDTH))
    print(colored("=" * WIDTH, CYAN))


def show_board(word, correct, wrong, message, color):
    show_header()

    print("Guess one letter at a time. Six wrong guesses allowed.\n")

    displayed_word = " ".join(
        letter.upper() if letter in correct else "_"
        for letter in word
    )

    remaining = MAX_WRONG_GUESSES - len(wrong)
    progress = "#" * remaining + "-" * len(wrong)

    print(colored(displayed_word.center(WIDTH), CYAN))
    print(f"\nWord length        : {len(word)} letters")
    print(f"Remaining attempts : {remaining}/{MAX_WRONG_GUESSES} [{progress}]")

    print(colored(
        "Correct letters    : " +
        (", ".join(correct).upper() or "None"), GREEN
    ))

    print(colored(
        "Wrong letters      : " +
        (", ".join(wrong).upper() or "None"), RED
    ))

    print("-" * WIDTH)
    print(colored(message, color))


def play_game():
    word = random.choice(WORDS)
    correct = []
    wrong = []

    message = "Let's begin! Enter your first letter."
    color = CYAN

    while len(wrong) < MAX_WRONG_GUESSES:

        show_board(word, correct, wrong, message, color)

        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not ('a' <= guess <= 'z'):
            message = "Please enter a single English letter."
            color = YELLOW

        elif guess in correct or guess in wrong:
            message = "You already guessed that letter. Try another."
            color = YELLOW

        elif guess in word:
            correct.append(guess)
            message = "Correct guess!"
            color = GREEN

        else:
            wrong.append(guess)
            message = "Incorrect guess!"
            color = RED

        if all(letter in correct for letter in word):
            show_board(
                word, correct, wrong,
                "Congratulations! You won!", GREEN
            )
            print(f"The word was: {word.upper()}")
            return True

    show_board(
        word, correct, wrong,
        "Game over! All six attempts used.", RED
    )

    print(f"The word was: {word.upper()}")
    return False


def main():
    games = 0
    wins = 0

    while True:
        won = play_game()
        games += 1

        if won:
            wins += 1

        print("\n" + "-" * WIDTH)
        print(f"SESSION SCORE | Played: {games} | Wins: {wins} | Losses: {games - wins}")

        while True:
            again = input("\nPlay again? (y/n): ").strip().lower()

            if again in ["y", "n"]:
                break

            print(colored("Please enter y or n.", YELLOW))

        if again == "n":
            print(colored("\nThanks for playing Hangman!", CYAN))
            break


if __name__ == "__main__":
    main()
