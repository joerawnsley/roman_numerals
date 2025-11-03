import unittest

class TestRomanNumerals(unittest.TestCase):

    def test_converts_1_to_I(self):
        self.assertEqual(convert_to_numerals(1), 'I')

    def test_converts_2_to_II(self):
        self.assertEqual(convert_to_numerals(2), 'II')

    def test_converts_3_to_III(self):
        self.assertEqual(convert_to_numerals(3), 'III')

    def test_converts_4_to_IV(self):
        self.assertEqual(convert_to_numerals(4), 'IV')

    

################################################

def convert_to_numerals(number):
    return 'I' * number

if __name__ == '__main__':
    unittest.main()

# table = {
#         1: 'I',
#         5: 'V',
#         10: 'X',
#         50: 'L',
#         100: 'C',
#         500: 'D',
#         1000: 'M'
#         }