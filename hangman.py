
import random

# List of 5 predefined words
words = ["apple", "tiger", "python", "flower", "school"]

# Computer randomly selects a word
secret_word = random.choice(words)

# Game variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")
print("Guess the hidden word!")
print("You have 6 incorrect guesses allowed.")

# Main game loop
while incorrect_guesses < max_attempts:

    # Display the word with guessed letters
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses:", incorrect_guesses)
    print("Guesses left:", max_attempts - incorrect_guesses)

    # Check whether player has won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        break

    # Get user input
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check the guess
    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

# Check losing condition
if incorrect_guesses == max_attempts:
    print("\nSorry! You lost the game.")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")
