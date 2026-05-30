# ============================================
# Hangman Game - A Text-Based Python Game
# ============================================
# This game randomly picks a word and the player
# tries to guess it one letter at a time.
# The player has 6 incorrect guesses before losing.
# ============================================

import random  # Used to randomly select a word from the list


def display_hangman(incorrect_guesses):
    """Display the hangman ASCII art based on the number of incorrect guesses."""
    stages = [
        # Stage 0: No incorrect guesses
        """
           ------
           |    |
           |
           |
           |
           |
        --------
        """,
        # Stage 1: Head
        """
           ------
           |    |
           |    O
           |
           |
           |
        --------
        """,
        # Stage 2: Body
        """
           ------
           |    |
           |    O
           |    |
           |
           |
        --------
        """,
        # Stage 3: Left arm
        """
           ------
           |    |
           |    O
           |   /|
           |
           |
        --------
        """,
        # Stage 4: Right arm
        r"""
           ------
           |    |
           |    O
           |   /|\
           |
           |
        --------
        """,
        # Stage 5: Left leg
        r"""
           ------
           |    |
           |    O
           |   /|\
           |   /
           |
        --------
        """,
        # Stage 6: Right leg (game over)
        r"""
           ------
           |    |
           |    O
           |   /|\
           |   / \
           |
        --------
        """,
    ]
    print(stages[incorrect_guesses])


def display_word(word, guessed_letters):
    """
    Display the word with underscores for unguessed letters
    and revealed letters for correct guesses.
    """
    # Build the display string: show the letter if guessed, otherwise show '_'
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()


def play_game():
    """Run a single round of the Hangman game."""

    # --- Word Selection ---
    # Predefined list of exactly 5 words to choose from
    word_list = ["python", "keyboard", "monitor", "variable", "function"]

    # Randomly select one word from the list
    secret_word = random.choice(word_list)

    # --- Game State Variables ---
    guessed_letters = []     # List to track all letters the player has guessed
    incorrect_guesses = 0    # Counter for wrong guesses
    max_incorrect = 6        # Maximum allowed incorrect guesses

    print("\n" + "=" * 50)
    print("       🎮  WELCOME TO HANGMAN!  🎮")
    print("=" * 50)
    print(f"The word has {len(secret_word)} letters. Good luck!")
    print(f"You can make {max_incorrect} incorrect guesses.\n")

    # --- Main Game Loop ---
    # Continue the loop while the player still has guesses remaining
    while incorrect_guesses < max_incorrect:

        # Display the current hangman state
        display_hangman(incorrect_guesses)

        # Display the current state of the word (with blanks)
        print(f"  Word: {display_word(secret_word, guessed_letters)}")
        print(f"  Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        print(f"  Incorrect guesses remaining: {max_incorrect - incorrect_guesses}")
        print("-" * 40)

        # --- Player Input ---
        guess = input("  Guess a letter: ").lower().strip()

        # --- Input Validation ---
        # Check if the input is a single alphabetic character
        if len(guess) != 1 or not guess.isalpha():
            print("\n  ⚠️  Invalid input! Please enter a single letter (a-z).\n")
            continue  # Skip to the next iteration of the loop

        # Check if the letter has already been guessed
        if guess in guessed_letters:
            print(f"\n  ⚠️  You already guessed '{guess}'. Try a different letter.\n")
            continue  # Skip to the next iteration of the loop

        # --- Process the Guess ---
        # Add the guessed letter to the list of guessed letters
        guessed_letters.append(guess)

        # Check if the guessed letter is in the secret word
        if guess in secret_word:
            print(f"\n  ✅  Correct! '{guess}' is in the word!\n")
        else:
            incorrect_guesses += 1
            print(f"\n  ❌  Incorrect! '{guess}' is not in the word.\n")

        # --- Win Condition Check ---
        # Check if all letters in the word have been guessed
        word_guessed = True
        for letter in secret_word:
            if letter not in guessed_letters:
                word_guessed = False
                break

        if word_guessed:
            # Player wins!
            print("=" * 50)
            print(f"  🎉  CONGRATULATIONS! You guessed the word: {secret_word}")
            print("=" * 50)
            return  # Exit the function (game over - win)

    # --- Lose Condition ---
    # If we exit the while loop, the player has run out of guesses
    display_hangman(incorrect_guesses)
    print("=" * 50)
    print(f"  💀  GAME OVER! You ran out of guesses.")
    print(f"  The word was: {secret_word}")
    print("=" * 50)


def main():
    """Main function to handle the play-again loop."""

    # --- Play Again Loop ---
    # Keep playing rounds until the player decides to quit
    while True:
        # Play one round of Hangman
        play_game()

        # Ask the player if they want to play again
        print()
        play_again = input("  Would you like to play again? (yes/no): ").lower().strip()

        # If the player does not want to play again, exit the loop
        if play_again not in ("yes", "y"):
            print("\n  Thanks for playing Hangman! Goodbye! 👋\n")
            break  # Exit the while loop


# --- Entry Point ---
# This ensures the game only runs when the script is executed directly
if __name__ == "__main__":
    main()
