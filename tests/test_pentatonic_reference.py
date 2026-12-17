import unittest

from pentatonic_reference import get_pentatonic_reference


class PentatonicReferenceTests(unittest.TestCase):
    def test_set_77_gets_octatonic_parent_label(self):
        refs = get_pentatonic_reference([0, 1, 4, 7, 9])
        self.assertIn('OCT 0,1 Pentatonic Subset', refs)

    def test_non_octatonic_set_does_not_get_octatonic_label(self):
        refs = get_pentatonic_reference([0, 2, 4, 7, 9])
        self.assertNotIn('OCT 0,1 Pentatonic Subset', refs)

    def test_set_282_has_one_major_pentatonic_alteration(self):
        refs = get_pentatonic_reference([0, 1, 4, 6, 8], [0, 4, 6, 8, 11])
        self.assertIn('Major Pentatonic 1 alteration', refs)

    def test_missing_source_yamaguchi_variants_are_recoverable(self):
        import add_yamaguchi

        mapping = add_yamaguchi.read_yamaguchi_mapping()
        self.assertEqual(mapping[(0, 3, 5, 7, 10)], '5-35(e)')
        self.assertEqual(mapping[(0, 3, 5, 7, 11)], '5-30(e)')


if __name__ == '__main__':
    unittest.main()
