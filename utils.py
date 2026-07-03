import logging
import os
import re

USER_AGENT = "BooksScraperBot/1.0 (+https://github.com/abdussalamabubakarmuhammad92-coder/books-scraper)"


def setup_logging(log_level=logging.INFO):
    """Setup logging configuration"""
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('scraper.log'),
            logging.StreamHandler()
        ]
    )


def clean_price(price_str):
    """Clean and convert price string to float, stripping any non-numeric characters
    (handles currency symbols and any stray encoding artifacts)."""
    cleaned = re.sub(r'[^\d.]', '', price_str)
    return float(cleaned)


def rating_to_number(rating_str):
    """Convert rating string to number."""
    ratings = {
        'One': 1,
        'Two': 2,
        'Three': 3,
        'Four': 4,
        'Five': 5
    }
    return ratings.get(rating_str, 0)


def ensure_data_directory():
    """Ensure the data directory exists."""
    os.makedirs('data', exist_ok=True)
