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
