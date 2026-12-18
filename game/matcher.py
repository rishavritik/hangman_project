"""
Matcher: It will match the letter with words 
Input: letter_input (by player): str, len(1), word
Output: bool (True: score (+1), False: score (-1))
"""

def is_letter_in_word(letter_input: str, secret_word: str) -> bool:
    return letter_input in secret_word