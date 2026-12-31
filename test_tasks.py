"""Standard-library unit tests for all four CodeAlpha programming tasks.

Run from this directory with ``python -m unittest -v``. The automation test
uses a temporary directory and does not change user files.
"""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from chatbot import REPLIES, chat, get_reply
from hangman import main as hangman_main, play_game
from stock_portfolio import calculate_total, collect_holdings
from task_automation import main as run_task_automation, move_jpg_files


class HangmanTests(unittest.TestCase):
    """Tests for Hangman win and loss conditions."""

    def test_round_wins_when_every_letter_is_guessed(self):
        guesses = iter(["a", "p", "l", "e"])
        messages = []
        won = play_game("apple", lambda _: next(guesses), messages.append)

        self.assertTrue(won)
        self.assertIn("You guessed the word! You win!", messages)

    def test_round_stops_after_six_incorrect_guesses(self):
        guesses = iter(["b", "c", "d", "f", "g", "h"])
        messages = []
        won = play_game("apple", lambda _: next(guesses), messages.append)

        self.assertFalse(won)
        self.assertIn("You are out of guesses. The word was: apple", messages)

    def test_player_can_replay_after_a_round(self):
        responses = iter(["a", "y", "a", "n"])
        messages = []

        with patch("hangman.random.choice", return_value="a"):
            hangman_main(lambda _: next(responses), messages.append)

        self.assertEqual(messages.count("You guessed the word! You win!"), 2)


class StockPortfolioTests(unittest.TestCase):
    """Tests for portfolio calculations and invalid holdings."""

    def test_calculates_total_for_multiple_stocks(self):
        self.assertEqual(calculate_total({"AAPL": 2, "TSLA": 1}), 610.0)

    def test_rejects_unknown_stock_and_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_total({"NOPE": 1})
        with self.assertRaises(ValueError):
            calculate_total({"AAPL": -1})

    def test_user_can_add_another_stock_after_a_purchase(self):
        responses = iter(["AAPL", "2", "maybe", "y", "TSLA", "1", "n"])
        messages = []

        holdings = collect_holdings(lambda _: next(responses), messages.append)

        self.assertEqual(holdings, {"AAPL": 2, "TSLA": 1})
        self.assertIn("Please enter 'y' or 'n'.", messages)


class TaskAutomationTests(unittest.TestCase):
    """Tests for moving image files without overwriting destination files."""

    def test_interactive_run_prompts_for_folders_and_reports_moved_count(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "source"
            destination = root / "destination"
            source.mkdir()
            (source / "photo.jpg").write_text("sample")
            responses = iter([str(source), str(destination)])
            messages = []

            with patch("sys.argv", ["task_automation.py"]):
                run_task_automation(lambda _: next(responses), messages.append)

            self.assertTrue((destination / "photo.jpg").exists())
            self.assertIn("Successfully moved 1 .jpg file(s).", messages)

    def test_moves_jpg_files_only_and_skips_name_collisions(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "source"
            destination = root / "destination"
            source.mkdir()
            destination.mkdir()
            (source / "photo.jpg").write_text("new photo")
            (source / "existing.JPG").write_text("source copy")
            (destination / "existing.JPG").write_text("destination copy")
            (source / "notes.txt").write_text("not an image")

            moved, skipped = move_jpg_files(source, destination)

            self.assertEqual(moved, ["photo.jpg"])
            self.assertEqual(skipped, ["existing.JPG"])
            self.assertFalse((source / "photo.jpg").exists())
            self.assertTrue((source / "existing.JPG").exists())
            self.assertTrue((source / "notes.txt").exists())
            self.assertEqual((destination / "existing.JPG").read_text(), "destination copy")


class ChatbotTests(unittest.TestCase):
    """Tests for chatbot responses to supported and unknown messages."""

    def test_known_and_unknown_messages(self):
        self.assertEqual(get_reply("  HELLO "), "Hi!")
        self.assertEqual(get_reply("how are you"), "I'm fine, thanks!")
        self.assertEqual(get_reply("THANK YOU"), "You're welcome!")
        self.assertEqual(
            get_reply(" WHAT ARE YOU DOING "),
            "I'm here, responding to your messages.",
        )
        self.assertEqual(get_reply("joke"), "Why do programmers prefer dark mode? Because light attracts bugs.")
        self.assertEqual(get_reply("bye"), "Goodbye!")
        self.assertEqual(get_reply("tell me a story"), "I'm not sure how to respond to that.")

    def test_chatbot_has_at_least_one_hundred_prepared_replies(self):
        self.assertGreaterEqual(len(REPLIES), 100)

    def test_chat_shows_typing_animation_and_waits_two_seconds_per_reply(self):
        responses = iter(["hi", "bye"])
        messages = []
        delays = []
        typing_frames = []

        chat(
            lambda _: next(responses),
            messages.append,
            delays.append,
            typing_frames.append,
        )

        self.assertEqual(sum(delays), 4.0)
        self.assertEqual(
            sum("Chatbot is typing" in frame for frame in typing_frames),
            8,
        )
        self.assertTrue(all(frame.startswith("\r") for frame in typing_frames))
        self.assertIn("Chatbot: Hi!", messages)
        self.assertIn("Chatbot: Goodbye!", messages)


if __name__ == "__main__":
    unittest.main()
