import unittest

import textkit


class ShortenTest(unittest.TestCase):
    def test_cuts_to_the_limit(self):
        self.assertEqual(textkit.shorten("abcdef", 3), "abc")

    def test_refuses_a_negative_limit(self):
        with self.assertRaises(ValueError):
            textkit.shorten("abc", -1)


class TitleCaseTest(unittest.TestCase):
    def test_preserves_case_after_the_first_letter(self):
        self.assertEqual(textkit.title_case("hELLo wOrld"), "HELLo WOrld")

    def test_preserves_whitespace(self):
        self.assertEqual(
            textkit.title_case("  one  two\tthree\nfour "),
            "  One  Two\tThree\nFour ",
        )

    def test_changes_only_the_first_letter_in_each_word(self):
        self.assertEqual(
            textkit.title_case("'don't' 2fast well-known 123"),
            "'Don't' 2Fast Well-known 123",
        )

    def test_empty_and_whitespace_only(self):
        self.assertEqual(textkit.title_case(""), "")
        self.assertEqual(textkit.title_case(" \t\n"), " \t\n")


if __name__ == "__main__":
    unittest.main()
