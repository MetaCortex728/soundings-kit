import unittest

from shelfmark.sortkey import shelf_key, shelf_order


class ShelfKeyTest(unittest.TestCase):
    def test_leading_article_set_aside(self):
        self.assertEqual(shelf_key("The Hobbit"), "hobbit")

    def test_article_alone_is_kept(self):
        self.assertEqual(shelf_key("The"), "the")

    def test_case_does_not_matter(self):
        self.assertEqual(shelf_order(["banana", "Apple"]), ["Apple", "banana"])

    def test_shelf_order(self):
        self.assertEqual(shelf_order(["The Wind", "A Hat", "Moon"]), ["A Hat", "Moon", "The Wind"])


if __name__ == "__main__":
    unittest.main()
