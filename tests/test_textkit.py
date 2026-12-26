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


class WordCountTest(unittest.TestCase):
    def test_empty_text_has_no_words(self):
        self.assertEqual(textkit.word_count(""), 0)

    def test_only_white_space_has_no_words(self):
        self.assertEqual(textkit.word_count(" \t\n "), 0)

    def test_counts_words_separated_by_any_white_space(self):
        self.assertEqual(textkit.word_count(" one two\tthree\n\nfour "), 4)


class IsBlankTest(unittest.TestCase):
    def test_empty_text_is_blank(self):
        self.assertIs(textkit.is_blank(""), True)

    def test_mixed_whitespace_is_blank(self):
        self.assertIs(textkit.is_blank(" \t\n\u00a0"), True)

    def test_plain_text_is_not_blank(self):
        self.assertIs(textkit.is_blank("hello"), False)

    def test_whitespace_around_text_does_not_make_it_blank(self):
        self.assertIs(textkit.is_blank(" \t0\n"), False)


class CountLinesTest(unittest.TestCase):
    def test_empty_text_has_no_lines(self):
        self.assertEqual(textkit.count_lines(""), 0)

    def test_counts_lines(self):
        self.assertEqual(textkit.count_lines("one\ntwo\r\nthree"), 3)

    def test_final_line_ending_adds_no_line(self):
        self.assertEqual(textkit.count_lines("one\ntwo\n"), 2)

    def test_counts_empty_lines(self):
        self.assertEqual(textkit.count_lines("\n"), 1)
        self.assertEqual(textkit.count_lines("one\n\ntwo"), 3)


class ReverseWordsTest(unittest.TestCase):
    def test_reverses_the_word_order(self):
        self.assertEqual(textkit.reverse_words("one two three"), "three two one")

    def test_joins_with_one_space(self):
        self.assertEqual(textkit.reverse_words("  one \t two\n\nthree "), "three two one")

    def test_keeps_a_single_word(self):
        self.assertEqual(textkit.reverse_words("one"), "one")

    def test_empty_and_white_space_give_empty_text(self):
        self.assertEqual(textkit.reverse_words(""), "")
        self.assertEqual(textkit.reverse_words(" \t\n "), "")


if __name__ == "__main__":
    unittest.main()
