"""
Defines the settings for the Hangman game.
This module contains configuration variables that can be adjusted to change the behavior of the game.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

class Settings:
    """
    Settings class to hold configuration variables for the Hangman game.
    """

    def __init__(self):
        """
        Initializes the settings with default values.
        """
        self.total_attempt = 5  # Total number of attempts allowed for the player
        self.list_path = BASE_DIR / "data" / "word" / "secret_words.txt"  # Path to the word list file
        self.score_per_correct_guess = 1  # Score increment for each correct guess
        self.score_plenty_per_wrong_guess = 1  # Score decrement for each wrong guess
        self.manual_mode = True  # Determines if the game is in bot mode (False) or manual mode (True)
        self.attempt_penalty = 1  # Penalty for each wrong attempt
        self.input_letter_length = 1  # Expected length of the input letter from the player
        self.max_attempt_time = 5  # Maximum time allowed for each attempt (in seconds)
        self.per_attempt_time = 5 # Time allowed for each attempt (in seconds)  
        self.max_attempts = 5  # Maximum number of attempts allowed for the player
settings = Settings()