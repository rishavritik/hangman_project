"""
Total attempt: (Attempt means it will be -1 whenever player guess is wrong.)
Input: attempt: bool (Input will come from is_letter_in_word function)
Output: int (Total attempt left)

"""
from config.settings import settings
def update_attempts(attempt: bool, total_attempt: int) -> int:
    """
    Updates the total attempts left based on the player's guess.

    Args:
        attempt (bool): True if the player guessed correctly, False otherwise.
        total_attempt (int): The current total attempts left.
    Returns:
        int: The updated total attempts left.
    """
    if not  attempt:
        total_attempt -= settings.attempt_penalty
    return total_attempt
