"""Spider to fetch metadata: entity IDs and US state lists from BBB.org.

Provides functions to discover available business categories
and US states for targeted crawling.
"""

import logging

from bs4 import BeautifulSoup

from bbb_crawler.config import SEARCH_URL, DEFAULT_SEARCH_PARAMS
from bbb_crawler.utils import fetch_page

logger = logging.getLogger(__name__)


def fetch_entity_ids():
    """Fetch available business category entity IDs from BBB search.

    Returns:
        List of entity ID strings (e.g. ['85354-000', '60226-000']).
    """
    params = DEFAULT_SEARCH_PARAMS.copy()
    params["find_id"] = "60226-000"
    params["page"] = "1"

    query = "&".join(f"{k}={v}" for k, v in params.items())
    url = f"{SEARCH_URL}?{query}"

    response = fetch_page(url)
    if not response:
        logger.error("Failed to fetch entity IDs")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    inputs = soup.find_all("input", {"name": "filter_category"})
    entity_ids = [tag["value"] for tag in inputs]

    logger.info("Found %d entity IDs", len(entity_ids))
    return entity_ids


def fetch_states():
    """Fetch list of US states available for filtering on BBB search.

    Returns:
        List of state code strings.
    """
    params = DEFAULT_SEARCH_PARAMS.copy()
    params["filter_category"] = "85354-000"
    params["find_id"] = "60226-000"
    params["page"] = "1"
    params["touched"] = "1"

    query = "&".join(f"{k}={v}" for k, v in params.items())
    url = f"{SEARCH_URL}?{query}"

    response = fetch_page(url)
    if not response:
        logger.error("Failed to fetch states list")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    inputs = soup.find_all("input", {"name": "filter_state"})
    states = [tag["value"] for tag in inputs]

    logger.info("Found %d states", len(states))
    return states
