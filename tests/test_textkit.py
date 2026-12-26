import unittest

import textkit


class ShortenTest(unittest.TestCase):
    def test_cuts_to_the_limit(self):
        self.assertEqual(textkit.shorten("abcdef", 3), "abc")

    def test_refuses_a_negative_limit(self):
        with self.assertRaises(ValueError):
            textkit.shorten("abc", -1)


class WordCountTest(unittest.TestCase):
    def test_empty_text_has_no_words(self):
        self.assertEqual(textkit.word_count(""), 0)

    def test_only_white_space_has_no_words(self):
        self.assertEqual(textkit.word_count(" \t\n "), 0)

    def test_counts_words_separated_by_any_white_space(self):
        self.assertEqual(textkit.word_count(" one two\tthree\n\nfour "), 4)


if __name__ == "__main__":
    unittest.main()
