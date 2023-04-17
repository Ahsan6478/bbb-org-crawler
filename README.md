# bbb-org-crawler

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

Web crawler for **BBB.org** (Better Business Bureau) business listings. Scrapes business profiles including BBB ratings, customer ratings, contact info, and years in business.

## Installation

```bash
pip install .
```

Or in development mode:

```bash
pip install -e ".[dev]"
```

## Usage

Run as a module:

```bash
python -m bbb_crawler
```

Or programmatically:

```python
from bbb_crawler.runner import run

records = run()
```

## Project Structure

```
bbb_crawler/
├── __init__.py              # Package version
├── __main__.py              # CLI entry point
├── config.py                # URLs, headers, constants
├── runner.py                # Main pipeline orchestrator
├── utils.py                 # HTTP helpers with retry logic
├── spiders/
│   ├── metadata_spider.py   # Fetches entity IDs and state lists
│   ├── listing_spider.py    # Crawls paginated search results
│   └── detail_spider.py     # Scrapes individual business profiles
└── exporters/
    ├── json_flattener.py    # Flattens nested JSON to flat dicts
    └── csv_exporter.py      # CSV export with column reordering
```

## Data Collected

For each business, the crawler extracts:

- **Business name and address** from structured LD+JSON data
- **BBB rating** (letter grade: A+, A, B+, etc.)
- **Customer rating** from reviews
- **Website URL**
- **Years in business**

## Configuration

Edit `bbb_crawler/config.py` to adjust:

- `USER_AGENTS` -- user agent rotation pool
- `MAX_RETRIES` / `RETRY_DELAY` -- retry behavior
- `REQUEST_TIMEOUT` -- HTTP timeout in seconds
- `OUTPUT_DIR` / `OUTPUT_FILENAME` -- output location

## Running Tests

```bash
pip install -e ".[dev]"
pytest
```
