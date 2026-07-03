import sys
import os
import unittest
from bs4 import BeautifulSoup

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import rating_to_number, clean_price
from scraper import extract_book_data

SAMPLE_HTML = """
<article class="product_pod">
    <div class="image_container">
        <a href="catalogue/a-light-in-the-attic_1000/index.html">
            <img src="media/cache/2c/da/book.jpg" alt="A Light in the Attic">
        </a>
    </div>
    <p class="star-rating Three">
        <i class="icon-star"></i>
    </p>
    <h3><a href="catalogue/a-light-in-the-attic_1000/index.html" title="A Light in the Attic">A Light in the Attic</a></h3>
    <div class="product_price">
        <p class="price_color">£51.77</p>
        <p class="instock availability">
            <i class="icon-ok"></i>
            In stock
        </p>
    </div>
</article>
"""


class TestUtils(unittest.TestCase):
    def test_clean_price(self):
        self.assertEqual(clean_price("£51.77"), 51.77)

    def test_clean_price_handles_encoding_artifacts(self):
        # Regression test: a mis-decoded £ symbol (e.g. 'Â£51.77') previously
        # crashed float() because only '£' was stripped, not the stray 'Â'.
        self.assertEqual(clean_price("Â£51.77"), 51.77)

    def test_rating_to_number_known_values(self):
        # Regression test: 'Five' was previously lowercase and silently
        # returned 0 for every 5-star book.
        self.assertEqual(rating_to_number("One"), 1)
        self.assertEqual(rating_to_number("Two"), 2)
        self.assertEqual(rating_to_number("Three"), 3)
        self.assertEqual(rating_to_number("Four"), 4)
        self.assertEqual(rating_to_number("Five"), 5)

    def test_rating_to_number_unknown_value(self):
        self.assertEqual(rating_to_number("Six"), 0)


class TestExtractBookData(unittest.TestCase):
    def setUp(self):
        soup = BeautifulSoup(SAMPLE_HTML, "html.parser")
        self.book_element = soup.find("article", class_="product_pod")

    def test_extract_book_data(self):
        data = extract_book_data(self.book_element)
        self.assertEqual(data["title"], "A Light in the Attic")
        self.assertEqual(data["price"], 51.77)
        self.assertEqual(data["rating"], 3)
        self.assertIn("In stock", data["availability"])
        self.assertTrue(data["book_url"].startswith("catalogue/"))


if __name__ == "__main__":
    unittest.main()
