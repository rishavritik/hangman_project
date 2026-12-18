"""Word_selector: It will randommlly select wword  frrom  
Files;-> data/words: secret_words
"""
from typing import List
import random
from pathlib import Path
from game.input_handler import get_secret_word


def load_words(list_path: str) -> List[str]:
    """
    It will load the list of words
    
    Args:
        list_path (Path): Path of the collection of words
            used for random selection in Bot mode. 

    returns:
        List[str]: Collection of words for random selection.
    """
    if not Path(list_path).exists(): 
        raise ValueError("Set the word list path, it's unavailable.")
    with Path(list_path).open("r", encoding="utf-8") as words:
        return [word.strip().lower() for word in words if word.strip()]

def select_secret_word(manual_mode: bool = True,  
             word_list: List[str] | None = None,
             )  -> str:
    """
    Select a secret word based on the selected game mode.

    Args:
        manual_mode (bool): Determine the game mode.
          True:  Secret word would be given by player.
          False: Bot select the random word.

        word_list (List[str] | None): Collection of words 
            used for random selection in Bot mode. Defaults to None.

    returns:     
        str: The selected secret word.
        
    """
    
   
    # Manual word selection
    if manual_mode:
        player_word = get_secret_word()
        if not player_word:
            raise ValueError("Secret word cann't be empty")
        return player_word.strip().lower()
     # For bot_mode
    else:
        if not word_list:
            raise ValueError("Word list cann't be empty")        
        return random.choice(word_list).strip().lower()