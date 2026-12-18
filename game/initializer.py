""""
Game Initializer: Initializes the game components and sets up the initial state.
"""

from config.settings import settings
from hint_manager import HintManager

from game.input_handler import get_letter_input, get_secret_word
from game.word_selector import select_secret_word, load_words
def initialize_game() -> str:
    """
    Initializes the game by setting up necessary components and configurations.
    This function can be expanded to include more initialization logic as needed.
    """
    input("Welcome to Hangman! Press Enter to start the game...")
    while True:
        choice  = input("Do you want to play in manual mode? (y/n): ").strip().lower()
        if choice in ['y', 'n']:
            manual_mode = choice == 'y'
            break
        else:
            print("Invalid input. Please enter 'y' for yes or 'n' for no.")
     
    if manual_mode:
        secret_word = select_secret_word(manual_mode=manual_mode)
        print(f"The secret word has been set. Let's start guessing!")
    else:
        print("Your opponent will be a bot. Let's start guessing!")
        list_of_words = load_words(settings.list_path)
        secret_word = select_secret_word(manual_mode=manual_mode, word_list=list_of_words)

    print(f"Secret word: {secret_word}") # Remove in production

    # Real Game Start From here, For Challenger
    hint_manager = HintManager(secret_word)
    print(f"The length of the secret word is: {hint_manager.word_length()}")
    # Start the game loop for the challenger to guess the word
    letters_guessed = get_letter_input()
    


    
        
    return secret_word



if __name__ == "__main__":
    word = initialize_game()
    print(word)