import unittest

from chord_tones import get_chord_tones


class ChordSymbolTests(unittest.TestCase):
    def test_augmented_eleventh_with_dominant_seventh(self):
        voicing = get_chord_tones([0, 3, 5, 7, 9], 7)

        self.assertEqual(voicing['chord_tones'], ['4', '#5', 'b7', '1', '9'])
        self.assertEqual(voicing['chord_symbol'], 'G+11')

    def test_suspended_seventh_without_augmented_fifth_stays_suspended(self):
        voicing = get_chord_tones([0, 5, 7, 10], 0)

        self.assertEqual(voicing['chord_symbol'], 'Csus7')

    def test_augmented_eleventh_with_major_third_keeps_seventh_explicit(self):
        voicing = get_chord_tones([0, 4, 5, 8, 10], 0)

        self.assertEqual(voicing['chord_symbol'], 'C+7(11)')

    def test_set_232_over_a_uses_flat_fifth_and_half_diminished_quality(self):
        voicing = get_chord_tones([0, 3, 5, 7, 9], 9)

        self.assertEqual(voicing['chord_tones'], ['b3', 'b5', 'b13', 'b7', '1'])
        self.assertEqual(voicing['chord_symbol'], 'Am7(b5, b13)')

    def test_flat_fifth_is_not_dropped_without_a_third(self):
        voicing = get_chord_tones([0, 2, 6, 9, 11], 0)

        self.assertIn('b5', voicing['chord_tones'])
        self.assertIn('b5', voicing['chord_symbol'])


if __name__ == '__main__':
    unittest.main()