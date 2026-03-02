import unittest

from rps import (
    RoundResult,
    ask_play_again,
    determine_winner,
    format_round_message,
    normalize_choice,
    play_round,
)


class TestNormalizeChoice(unittest.TestCase):
    def test_accepts_valid_letters_case_insensitive(self):
        self.assertEqual(normalize_choice("r"), "R")
        self.assertEqual(normalize_choice("P"), "P")
        self.assertEqual(normalize_choice(" s "), "S")

    def test_rejects_invalid_values(self):
        self.assertIsNone(normalize_choice(""))
        self.assertIsNone(normalize_choice("rock"))
        self.assertIsNone(normalize_choice("x"))


class TestDetermineWinner(unittest.TestCase):
    def test_tie(self):
        self.assertEqual(determine_winner("R", "R"), "tie")

    def test_player_wins(self):
        self.assertEqual(determine_winner("R", "S"), "player")
        self.assertEqual(determine_winner("S", "P"), "player")
        self.assertEqual(determine_winner("P", "R"), "player")

    def test_opponent_wins(self):
        self.assertEqual(determine_winner("S", "R"), "opponent")
        self.assertEqual(determine_winner("P", "S"), "opponent")
        self.assertEqual(determine_winner("R", "P"), "opponent")


class TestRoundHelpers(unittest.TestCase):
    def test_play_round_with_fixed_cpu_choice(self):
        result = play_round("r", "s")
        self.assertEqual(result, RoundResult(player_choice="R", opponent_choice="S", winner="player"))

    def test_play_round_rejects_invalid_player_choice(self):
        with self.assertRaises(ValueError):
            play_round("invalid", "R")

    def test_format_round_message(self):
        msg = format_round_message(RoundResult("P", "R", "player"))
        self.assertIn("You chose: Paper", msg)
        self.assertIn("I chose: Rock", msg)
        self.assertIn("You win!", msg)


class TestAskPlayAgain(unittest.TestCase):
    def test_yes_returns_true(self):
        inputs = iter(["yes"])
        printed = []
        result = ask_play_again(input_fn=lambda _: next(inputs), print_fn=printed.append)
        self.assertTrue(result)
        self.assertEqual(printed, [])

    def test_no_returns_false_and_prints_message(self):
        inputs = iter(["no"])
        printed = []
        result = ask_play_again(input_fn=lambda _: next(inputs), print_fn=printed.append)
        self.assertFalse(result)
        self.assertEqual(printed, ["Thank you for playing!"])

    def test_reprompts_after_invalid_answer(self):
        inputs = iter(["maybe", "yes"])
        printed = []
        result = ask_play_again(input_fn=lambda _: next(inputs), print_fn=printed.append)
        self.assertTrue(result)
        self.assertEqual(printed, ["Please answer with Yes or No."])


if __name__ == "__main__":
    unittest.main()
