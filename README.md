# Books Scraper

A configurable, polite web scraper that collects book data (title, price, rating, availability, image, and product URL) from [books.toscrape.com](https://books.toscrape.com/), a site built for practicing web scraping.

## Features

- **Paginated scraping** — automatically follows "next page" links until the requested page count or the last page is reached
- **Polite by design** — sends a descriptive User-Agent and pauses between requests instead of hammering the server
- **Resilient** — automatically retries failed requests (network errors, 429/500/502/503/504 responses) with exponential backoff
- **Configurable via CLI** — control page count, request delay, and output format without touching the code
- **Multiple export formats** — save results as CSV, JSON, or both
- **Tested** — core parsing logic is covered by unit tests, including a regression test for a rating-parsing bug found during development

## Tech Stack

- **Python 3**
- [`requests`](https://pypi.org/project/requests/) — HTTP requests with session-based retry handling
- [`BeautifulSoup4`](https://pypi.org/project/beautifulsoup4/) — HTML parsing

## Getting Started

### Installation

```bash
git clone https://github.com/abdussalamabubakarmuhammad92-coder/books-scraper.git
cd books-scraper
pip install -r requirements.txt
```

### Usage

Basic run (scrapes 5 pages, saves to `data/books.csv`):

```bash
python main.py
```

With options:

```bash
python main.py --pages 10 --delay 0.5 --format both --output data/all_books
```

| Flag | Description | Default |
|---|---|---|
| `--pages` | Number of pages to scrape | `5` |
| `--delay` | Seconds to wait between page requests | `1.0` |
| `--format` | `csv`, `json`, or `both` | `csv` |
| `--output` | Output filename, without extension | `data/books` |

### Running Tests

```bash
python -m unittest discover tests -v
```

## Project Structure

```
books-scraper/
├── main.py           # CLI entry point
├── scraper.py         # Core scraping logic (fetching, parsing, saving)
├── utils.py           # Helper functions (logging, price/rating parsing)
├── tests/
│   └── test_scraper.py
├── data/               # Scraped output (CSV/JSON) lands here
└── requirements.txt
```

## A Bug I Found (and Fixed) During Development

The rating parser originally mapped the site's `Five` CSS class using a lowercase `'five'` key, so every 5-star book was silently recorded as a 0-star book — no errors, no warnings, just wrong data. I caught it during a code review pass, fixed the mapping, and added a regression test specifically to make sure it can't silently reappear.

## Possible Future Improvements

- [ ] Add a `--category` flag to scrape specific book genres instead of the full catalogue
- [ ] Store results in SQLite for querying instead of flat files
- [ ] Add concurrent page fetching (with rate limiting preserved) for faster large scrapes
- [ ] Package as a proper CLI tool with `setup.py` / `pyproject.toml`

## Author

**Abdussalam Abubakar**

## License

MIT
