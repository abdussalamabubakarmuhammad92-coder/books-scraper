import csv
import json
import logging
import time

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from utils import setup_logging, clean_price, rating_to_number, ensure_data_directory, USER_AGENT

setup_logging()


def make_session():
    """Create a requests session with a proper User-Agent and automatic retries."""
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})

    retries = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
    )
    adapter = HTTPAdapter(max_retries=retries)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


def fetch_page(session, url):
    """Fetch a page and return a BeautifulSoup object."""
    logging.info(f"Fetching page: {url}")
    response = session.get(url, timeout=10)
    response.raise_for_status()
    response.encoding = 'utf-8'
    return BeautifulSoup(response.text, 'html.parser')


def extract_book_data(book_element):
    """Extract data from a single book element"""
    title = book_element.find('h3').find('a')['title']
    price_str = book_element.find('p', class_='price_color').text.strip()
    price = clean_price(price_str)
    rating_str = book_element.find('p', class_='star-rating')['class'][1]
    rating = rating_to_number(rating_str)
    availability = book_element.find('p', class_='instock availability').text.strip()
    image_url = book_element.find('img')['src']
    book_url = book_element.find('h3').find('a')['href']

    return {
        'title': title,
        'price': price,
        'rating': rating,
        'availability': availability,
        'image_url': image_url,
        'book_url': book_url
    }


def scrape_books(base_url="https://books.toscrape.com/", max_pages=5, delay=1.0):
    """Scrape books from the site, pausing `delay` seconds between requests."""
    books = []
    session = make_session()

    for page in range(1, max_pages + 1):
        url = base_url if page == 1 else f"{base_url}catalogue/page-{page}.html"

        try:
            soup = fetch_page(session, url)
            book_elements = soup.find_all('article', class_='product_pod')

            for book in book_elements:
                books.append(extract_book_data(book))

            logging.info(f"Scraped page {page}, found {len(book_elements)} books")

            next_button = soup.find('li', class_='next')
            if not next_button:
                break

        except requests.RequestException as e:
            logging.error(f"Error scraping page {page}: {e}")
            break
        except Exception as e:
            logging.error(f"Unexpected error scraping page {page}: {e}")
            break

        time.sleep(delay)

    return books


def save_to_csv(books, filename='data/books.csv'):
    """Save books data to a CSV file."""
    ensure_data_directory()

    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['title', 'price', 'rating', 'availability', 'image_url', 'book_url']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)

    logging.info(f"Saved {len(books)} books to {filename}")


def save_to_json(books, filename='data/books.json'):
    """Save books data to a JSON file."""
    ensure_data_directory()

    with open(filename, 'w', encoding='utf-8') as jsonfile:
        json.dump(books, jsonfile, indent=2, ensure_ascii=False)

    logging.info(f"Saved {len(books)} books to {filename}")


if __name__ == "__main__":
    books = scrape_books()
    save_to_csv(books)
