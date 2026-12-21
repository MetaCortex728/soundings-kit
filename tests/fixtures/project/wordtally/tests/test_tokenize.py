import unittest

from wordtally.tokenize import count_words, tokens


class TokenizeTest(unittest.TestCase):
    def test_plain_words(self):
        self.assertEqual(tokens("The cat sat."), ["The", "cat", "sat"])

    def test_apostrophe_inside_word(self):
        self.assertEqual(tokens("don't stop"), ["don't", "stop"])

    def test_digits_are_words(self):
        self.assertEqual(count_words("In 1999 we left"), 4)

    def test_hyphen_separates(self):
        self.assertEqual(tokens("well-known"), ["well", "known"])

    def test_empty(self):
        self.assertEqual(count_words(""), 0)


if __name__ == "__main__":
    unittest.main()
