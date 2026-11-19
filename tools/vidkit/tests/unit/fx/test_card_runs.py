import unittest

from vidkit.core import VidkitError
from vidkit.fx import CardLine
from vidkit.fx.impl.card_runs import row_runs


class TestCardRuns(unittest.TestCase):
    def test_a_phrase_is_found_without_regard_to_case_and_across_wrapped_rows(self):
        """VK-80: the emphasised phrase of a card line is the first occurrence, found without regard to case, and a phrase that wraps over two rows is hot on both."""
        self.assertEqual(row_runs("A B C", ["A B", "C"], ["b c"]), [((0, 2, False), (2, 3, True)), ((0, 1, True),)])
        self.assertEqual(row_runs("one two", ["one two"], []), [()])
        self.assertEqual(row_runs("one two", ["one two"], ["absent"]), [()])

    def test_only_the_first_occurrence_is_hot(self):
        """VK-80: a phrase that appears twice in the line is emphasised once, at its first place."""
        runs = row_runs("go go", ["go go"], ["go"])[0]
        self.assertEqual(runs, ((0, 2, True), (2, 5, False)))

    def test_a_card_line_opacity_outside_zero_to_one_is_refused_and_one_is_the_default(self):
        """VK-80: a line has full opacity unless it says otherwise; a value outside 0..1 is a VidkitError that says how to fix it."""
        self.assertEqual((CardLine("x").opacity, CardLine("x").marks), (1.0, ()))
        for bad in (-0.1, 1.5):
            with self.assertRaises(VidkitError):
                CardLine("x", "body", bad)


if __name__ == "__main__":
    unittest.main()
