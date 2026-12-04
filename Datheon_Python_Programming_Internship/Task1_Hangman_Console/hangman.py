import random

WORD_BANK = [
    "python",
    "hangman",
    "computer",
    "keyboard",
    "function",
    "variable",
    "programming"
]

MAX_MISTAKES = 6
HANGMAN_STAGES = [
    r"""
     +---+
     |   |
         |
         |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
         |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
    /|\  |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
    /|\  |
    /    |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
    /|\  |
    / \  |
    =========
    """
]
secret_word = random.choice(WORD_BANK)
guessed_letters = set()
mistakes = 0

print("Welcome to Hangman!")
print(f"The secret word has {len(secret_word)} letters.")
def display_word():
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )


while mistakes < MAX_MISTAKES and not all(
    letter in guessed_letters for letter in secret_word
):
    print("\nWord:", display_word())

    if guessed_letters:
        print("Guessed letters:", ", ".join(sorted(guessed_letters)))

    print(f"Mistakes: {mistakes}/{MAX_MISTAKES}")
    guess = input("Guess one letter: ").strip().lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try another.")
        continue

    guessed_letters.add(guess)

    if guess in secret_word:
        print("Good guess!")
    else:
        mistakes += 1
        print("That letter isn’t in the word.")
        print(HANGMAN_STAGES[mistakes])
print("\nFinal word:", display_word())

if all(letter in guessed_letters for letter in secret_word):
    print("You guessed the word! You win!")
else:
    print(f"Out of guesses! The word was: {secret_word}")