from config.settings import settings

def update_score(correct_guess: bool, current_score: int = 0) -> int:
    """
    Updates the player's score based on whether their guess was correct.
    
    Args:
        correct_guess (bool): True if the player's guess was correct, False otherwise.
        current_score (int): The player's current game state score. Defaults to 0.
    Returns:
        int: The updated score after applying the guess result.
        """
    if correct_guess:
        current_score += settings.score_per_correct_guess
    else:
        current_score -= settings.score_plenty_per_wrong_guess
    return current_score

