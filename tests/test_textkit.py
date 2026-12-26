import unittest

import textkit


class ShortenTest(unittest.TestCase):
    def test_cuts_to_the_limit(self):
        self.assertEqual(textkit.shorten("abcdef", 3), "abc")

    def test_refuses_a_negative_limit(self):
        with self.assertRaises(ValueError):
            textkit.shorten("abc", -1)


if __name__ == "__main__":
    unittest.main()
