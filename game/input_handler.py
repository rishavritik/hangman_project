"""
Handles user input for the Hangman game, including letter guesses and secret word entry.
This module provides functions to get and validate user input, ensuring that the input meets the game's requirements

Input: 
    - letter_input (str): A single letter guessed by the player.
    - secret_word (str): The secret word entered by the second player in manual mode.
Output: 
    - Validated input for the game, ensuring it meets the required criteria.
"""

from config.settings import settings
def get_letter_input() -> str:
    """
    Gets a single letter input from the player and validates it.
    Returns:
        str: A validated single letter input from the player.
    """
    while  True:
        letter_input = input("Enter a letter: ").strip().lower()
        if len(letter_input) != settings.input_letter_length or not letter_input.isalpha():
            print("Invalid input. Please enter a single letter.")
        else:
            return letter_input

def get_secret_word() -> str:
    """
    Gets the secret word input from the second player in manual mode and validates it.
    Returns:
        str: A validated secret word input from the second player.
    """
    while True:
        secret_word = input("Enter the secret word: ").strip().lower()
        if secret_word:
            if not secret_word.isalpha():
                print("Invalid input. Please enter a valid word (letters only).")
            else:
                return secret_word
        else:
            raise ValueError("Word not given, enter a word.")
        