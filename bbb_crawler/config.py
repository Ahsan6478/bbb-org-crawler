"""Crawler configuration.

Central configuration for the BBB.org crawler including
URLs, request settings, and output paths.
"""

BASE_URL = "https://www.bbb.org"
SEARCH_URL = BASE_URL + "/search"

DEFAULT_SEARCH_PARAMS = {
    "find_country": "USA",
    "find_entity": "60226-000",
    "find_text": "Collections Agencies",
    "find_type": "Category",
    "sort": "Relevance",
}

REQUEST_TIMEOUT = 30
MAX_RETRIES = 3
RETRY_DELAY = 2

OUTPUT_DIR = "data"
OUTPUT_FILENAME = "bbb_data"
