"""
Book Scraper's main entry point.
Scrapes books.toscrape.com and saves results to CSV and/or JSON.
"""
import argparse

from scraper import scrape_books, save_to_csv, save_to_json


def parse_args():
    parser = argparse.ArgumentParser(description="Scrape book data from books.toscrape.com")
    parser.add_argument("--pages", type=int, default=5,
                         help="Number of pages to scrape (default: 5)")
    parser.add_argument("--delay", type=float, default=1.0,
                         help="Delay in seconds between page requests (default: 1.0)")
    parser.add_argument("--format", choices=["csv", "json", "both"], default="csv",
                         help="Output format (default: csv)")
    parser.add_argument("--output", type=str, default=None,
                         help="Output filename without extension (default: data/books)")
    return parser.parse_args()


def main():
    args = parse_args()
    print("Starting book scraper...")

    books = scrape_books(max_pages=args.pages, delay=args.delay)

    base_name = args.output or "data/books"

    if args.format in ("csv", "both"):
        save_to_csv(books, filename=f"{base_name}.csv")
    if args.format in ("json", "both"):
        save_to_json(books, filename=f"{base_name}.json")

    print(f"Scraping complete! Collected {len(books)} books.")


if __name__ == "__main__":
    main()
