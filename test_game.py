import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import game


class GameTests(unittest.TestCase):
    def play(self, survivor, commands):
        output = io.StringIO()
        with patch("game.random.choice", return_value=survivor), \
                patch("builtins.input", side_effect=commands), \
                redirect_stdout(output):
            game.main()
        return output.getvalue()

    def test_rescues_survivor(self):
        output = self.play((0, 1), ["e"])
        self.assertIn("signal distance: 1", output)
        self.assertIn("You found and rescued the survivor!", output)

    def test_invalid_moves_do_not_use_a_turn(self):
        output = self.play((0, 1), ["n", "invalid", "e"])
        self.assertIn("You cannot leave the search area.", output)
        self.assertIn("Choose n, s, e, w, or q.", output)
        self.assertEqual(output.count("moves left: 12"), 3)
        self.assertIn("You found and rescued the survivor!", output)

    def test_out_of_moves(self):
        output = self.play((4, 4), ["e", "w"] * 6)
        self.assertIn("Out of moves. The survivor was not found.", output)

    def test_quit_and_end_of_input(self):
        self.assertIn("Search ended.", self.play((4, 4), ["q"]))
        self.assertIn("Search ended.", self.play((4, 4), [EOFError()]))

    def test_survivor_cannot_start_at_player_position(self):
        with patch("game.random.choice", side_effect=lambda locations: locations[-1]) as choice, \
                patch("builtins.input", return_value="q"), \
                redirect_stdout(io.StringIO()):
            game.main()
        self.assertNotIn((0, 0), choice.call_args.args[0])
        self.assertEqual(len(choice.call_args.args[0]), game.SIZE ** 2 - 1)


if __name__ == "__main__":
    unittest.main()
