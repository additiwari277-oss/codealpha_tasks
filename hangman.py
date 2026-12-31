"""Console Hangman game using a fixed list of five words.

Run this module with ``python hangman.py`` to play a randomly selected round.
The game accepts one letter per guess and allows six incorrect guesses.
"""

import random
from typing import Callable, Optional


WORDS = ("python", "hangman", "computer", "programming", "keyboard")
MAX_INCORRECT_GUESSES = 6


def play_game(
    word: Optional[str] = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> bool:
    """Play one round and return whether the player guessed the word.

    Args:
        word: Optional word for the round; if omitted, one of ``WORDS`` is chosen.
        input_fn: Function used to prompt for a guess.
        output_fn: Function used to display game messages.

    Returns:
        ``True`` when every letter is guessed, otherwise ``False`` after six
        incorrect guesses.
    """
    secret = (word or random.choice(WORDS)).lower()
    guessed = set()
    incorrect_guesses = 0

    while True:
        masked_word = " ".join(letter if letter in guessed else "_" for letter in secret)
        output_fn("\nWord: " + masked_word)
        output_fn("Incorrect guesses remaining: " + str(MAX_INCORRECT_GUESSES - incorrect_guesses))

        if all(letter in guessed for letter in secret):
            output_fn("You guessed the word! You win!")
            return True

        if incorrect_guesses == MAX_INCORRECT_GUESSES:
            output_fn("You are out of guesses. The word was: " + secret)
            return False

        guess = input_fn("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            output_fn("Please enter one letter.")
            continue
        if guess in guessed:
            output_fn("You already guessed that letter.")
            continue

        guessed.add(guess)
        if guess not in secret:
            incorrect_guesses += 1


def main(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Play Hangman rounds until the player chooses not to replay."""
    output_fn("Welcome to Hangman!")
    while True:
        play_game(input_fn=input_fn, output_fn=output_fn)
        replay = input_fn("Play again? (y/n): ").strip().lower()
        if replay not in ("y", "yes"):
            break


if __name__ == "__main__":
    main()
