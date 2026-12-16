import unittest

from scripts.export_appendix_tables import get_displayed_chord_symbol


class AppendixChordSymbolTests(unittest.TestCase):
    def test_includes_natural_nine_alongside_altered_nines(self):
        voicing = {
            "chord_tones": ["1", "b9", "9", "#9", "3"],
            "chord_symbol": "C(b9, #9)",
        }

        self.assertEqual(get_displayed_chord_symbol(voicing), "C(b9, 9, #9)")

    def test_keeps_existing_symbol_when_ninths_do_not_need_merging(self):
        voicing = {
            "chord_tones": ["1", "b9", "3"],
            "chord_symbol": "Cm(b9)",
        }

        self.assertEqual(get_displayed_chord_symbol(voicing), "Cm(b9)")


if __name__ == "__main__":
    unittest.main()