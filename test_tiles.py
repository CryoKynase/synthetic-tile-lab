import unittest

from tiles import tiles_needed


class TileTests(unittest.TestCase):
    def test_empty_rectangle(self):
        for width, height in [(0, 0), (0, 5), (5, 0)]:
            with self.subTest(width=width, height=height):
                self.assertEqual(tiles_needed(width, height, 3), 0)

    def test_exact_fit(self):
        self.assertEqual(tiles_needed(4, 6, 2), 6)

    def test_partial_edges(self):
        self.assertEqual(tiles_needed(5, 4, 2), 6)
        self.assertEqual(tiles_needed(4, 5, 2), 6)
        self.assertEqual(tiles_needed(5, 5, 2), 9)

    def test_smaller_than_one_tile(self):
        self.assertEqual(tiles_needed(1, 1, 4), 1)

    def test_large_integer_boundary(self):
        self.assertEqual(tiles_needed(2**60 + 1, 2, 2), 2**59 + 1)


if __name__ == "__main__":
    unittest.main()
