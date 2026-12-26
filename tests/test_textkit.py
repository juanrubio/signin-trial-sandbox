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


class WrapTextTest(unittest.TestCase):
    def test_empty_text(self):
        self.assertEqual(textkit.wrap_text("", 5), "")

    def test_exact_fit(self):
        self.assertEqual(textkit.wrap_text("one two", 7), "one two")

    def test_wraps_before_the_next_word(self):
        self.assertEqual(textkit.wrap_text("one two", 6), "one\ntwo")

    def test_fills_each_line_in_order(self):
        self.assertEqual(textkit.wrap_text("a bb c dd e", 4), "a bb\nc dd\ne")

    def test_keeps_long_words_whole(self):
        self.assertEqual(textkit.wrap_text("a well-known word b", 3), "a\nwell-known\nword\nb")

    def test_width_one(self):
        self.assertEqual(textkit.wrap_text("ab c d", 1), "ab\nc\nd")

    def test_normalizes_spaces_and_tabs(self):
        self.assertEqual(textkit.wrap_text("  a\tb   c ", 3), "a b\nc")

    def test_keeps_empty_lines_and_final_newline(self):
        self.assertEqual(textkit.wrap_text("\na b\n\n\nc\n", 1), "\na\nb\n\n\nc\n")

    def test_preserves_line_boundaries(self):
        self.assertEqual(textkit.wrap_text("a\r\nb\r \tc\nd", 10), "a\nb\nc\nd")

    def test_whitespace_only_line(self):
        self.assertEqual(textkit.wrap_text("a\n \t\nb", 3), "a\n\nb")

    def test_zero_width_even_for_empty_text(self):
        with self.assertRaises(ValueError):
            textkit.wrap_text("", 0)

    def test_negative_width(self):
        with self.assertRaises(ValueError):
            textkit.wrap_text("abc", -1)


class SlugifyTest(unittest.TestCase):
    def test_joins_lower_case_words_with_a_hyphen(self):
        self.assertEqual(textkit.slugify("One TWO  three"), "one-two-three")

    def test_punctuation_separates_words(self):
        self.assertEqual(textkit.slugify("  Hello, World! "), "hello-world")
        self.assertEqual(textkit.slugify("don't_stop -- now"), "don-t-stop-now")

    def test_keeps_digits_and_non_ascii_letters(self):
        self.assertEqual(textkit.slugify("Caf\u00e9 No. 42"), "caf\u00e9-no-42")

    def test_keeps_combining_marks_in_a_word(self):
        self.assertEqual(textkit.slugify("Cafe\u0301 ok"), "cafe\u0301-ok")

    def test_text_without_words_gives_empty_text(self):
        self.assertEqual(textkit.slugify(""), "")
        self.assertEqual(textkit.slugify(" -- !? "), "")


class UnslugifyTest(unittest.TestCase):
    def test_changes_hyphens_to_spaces(self):
        self.assertEqual(textkit.unslugify("one-two-three"), "one two three")

    def test_extra_hyphens_and_white_space_add_no_space(self):
        self.assertEqual(textkit.unslugify("--one -- two- \tthree--"), "one two three")

    def test_keeps_the_letter_case(self):
        self.assertEqual(textkit.unslugify("One-TWO"), "One TWO")

    def test_text_without_words_gives_empty_text(self):
        self.assertEqual(textkit.unslugify(""), "")
        self.assertEqual(textkit.unslugify(" - -- "), "")


class TruncateWordsTest(unittest.TestCase):
    def test_keeps_first_words_and_punctuation(self):
        self.assertEqual(textkit.truncate_words("One, TWO! three", 2), "One, TWO!")

    def test_joins_words_with_one_space(self):
        self.assertEqual(textkit.truncate_words("  a\tb  \nc ", 3), "a b c")

    def test_count_above_word_count(self):
        self.assertEqual(textkit.truncate_words("one   two", 5), "one two")

    def test_zero_count(self):
        self.assertEqual(textkit.truncate_words("one two", 0), "")

    def test_text_without_words(self):
        self.assertEqual(textkit.truncate_words("", 2), "")
        self.assertEqual(textkit.truncate_words(" \t\n", 2), "")

    def test_rejects_negative_count(self):
        with self.assertRaises(ValueError):
            textkit.truncate_words("one two", -1)


if __name__ == "__main__":
    unittest.main()
