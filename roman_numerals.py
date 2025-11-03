import unittest

class TestRomanNumerals(unittest.TestCase):

    def test_converts_integer_to_fixed_integer_values(self):
        self.assertEqual(convert_to_numerals(1), 'I')
        self.assertEqual(convert_to_numerals(5), 'V')
        self.assertEqual(convert_to_numerals(10), 'X')
        self.assertEqual(convert_to_numerals(50), 'L')
        self.assertEqual(convert_to_numerals(100), 'C')
        self.assertEqual(convert_to_numerals(500), 'D')
        self.assertEqual(convert_to_numerals(1000), 'M')

################################################

def convert_to_numerals(number):
    table = {
        1: 'I',
        5: 'V',
        10: 'X',
        50: 'L',
        100: 'C',
        500: 'D',
        1000: 'M'
        }

    return table[number]  

if __name__ == '__main__':
    unittest.main()