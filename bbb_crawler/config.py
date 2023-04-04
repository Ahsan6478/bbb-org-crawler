"""Crawler configuration."""

BASE_URL = "https://www.bbb.org"
SEARCH_URL = BASE_URL + "/search"

DEFAULT_SEARCH_PARAMS = {
    "find_country": "USA",
    "find_entity": "60226-000",
    "find_text": "Collections Agencies",
    "find_type": "Category",
    "sort": "Relevance",
}
