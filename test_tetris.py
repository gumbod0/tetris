import unittest

from tetris import Game, HEIGHT, Piece, WIDTH


class PieceLockTests(unittest.TestCase):
    def setUp(self):
        self.game = Game(seed=42)
        self.game.piece = Piece("O")

    def test_blocked_piece_above_board_ends_game_without_writing_cells(self):
        game = self.game
        game.board[1][game.piece.x + 1] = "T"
        before = [row[:] for row in game.board]

        self.assertTrue(game.tick())

        self.assertTrue(game.over)
        self.assertEqual(game.board, before)
        self.assertEqual(game.lines, 0)
        self.assertEqual(game.score, 0)

    def test_hard_drop_clears_two_rows_and_shifts_the_stack(self):
        game = self.game
        for y in (HEIGHT - 2, HEIGHT - 1):
            game.board[y] = ["J"] * WIDTH
            game.board[y][game.piece.x + 1] = None
            game.board[y][game.piece.x + 2] = None
        game.board[HEIGHT - 3][0] = "T"
        next_kind = game.next_kind

        game.hard_drop()

        self.assertEqual(game.lines, 2)
        self.assertEqual(game.score, 2 * (HEIGHT - 1) + 300)
        self.assertEqual(game.board[-1], ["T"] + [None] * (WIDTH - 1))
        self.assertTrue(all(row == [None] * WIDTH for row in game.board[:-1]))
        self.assertEqual(game.piece.kind, next_kind)
        self.assertFalse(game.over)


if __name__ == "__main__":
    unittest.main()
