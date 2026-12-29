
import random

# List of words
words = ["python", "apple", "school", "computer", "flower"]

# Hangman diagrams
stages = [
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """
]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Total attempts
attempts = 6

print("===== WELCOME TO HANGMAN GAME =====")

while attempts > 0:

    # Display Hangman diagram
    print(stages[6 - attempts])

    # Display the word with blanks
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("Word:", display)

    print("Attempts remaining:", attempts)

    # Check whether the player has guessed the word
    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You won!")
        break

    # Get input from the user
    guess = input("\nGuess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet!")
        continue

    # Check repeated letters
    if guess in guessed_letters:
        print("You have already guessed this letter!")
        continue

    # Store the guessed letter
    guessed_letters.append(guess)

    # Check whether the letter is correct or wrong
    if guess in word:
        print("\nCorrect guess!")

    else:
        attempts -= 1
        print("\nWrong guess!")

# Winning condition
    if all(letter in guessed_letters for letter in word):
        print("\nWord:", " ".join(word))
        print("CONGRATULATIONS! YOU WON!")
        break

# Losing condition
else:
    print(stages[0])
    print("\nGAME OVER!")
    print("The correct word was:", word)

print("\n===== THANK YOU FOR PLAYING! =====")