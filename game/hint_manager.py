"""
hint_manager: Help Challenger to move in the right direction by giving some hint.
"""

import random

class HintManager:
    def __init__(self, secret_word: str):
        if not secret_word:
            raise ValueError("Secret word cannot be empty.")
        self.secret_word = secret_word.lower()
        self.hint_used = False
        self.random_index = None
        # self.hint_again = False
        self.reveal_indices = set()  # To keep track of revealed indices
        
    # Get the length of the secret word
    def word_length(self) -> int:
        """
        Returns the length of the secret word.
        """
        return len(self.secret_word)


    # Reveal a letter from the secret word as a hint
    def reveal_letter(self) -> str:
        """
        Reveals a letter from the secret word as a hint.
        Returns:
            str: A Letter from the secret word.
        """
        all_indices = set(range(len(self.secret_word)))
        available_indices = all_indices - self.reveal_indices

        if not available_indices:
            raise ValueError("All letters have already been revealed.")
        
        index = random.choice(list(available_indices))

        self.reveal_indices.add(index)  # Track the revealed index
        self.random_index = index
        self.hint_used = True
        
        return self.secret_word[index]

# dfdfsdfdskjf