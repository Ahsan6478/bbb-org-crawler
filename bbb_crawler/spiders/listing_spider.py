"""Spider to crawl business listing URLs from BBB search result pages.

Handles pagination automatically and deduplicates links
across multiple search queries.
"""

import logging

from bs4 import BeautifulSoup

from bbb_crawler.utils import fetch_page

logger = logging.getLogger(__name__)

LISTING_LINK_CLASS = "text-blue-medium css-1jw2l11 eou9tt70"


def fetch_listings(url, seen_links=None):
    """Crawl paginated search results and collect business listing URLs.

    Args:
        url: The initial search results page URL (must include page=1).
        seen_links: Set of already-seen URLs to skip duplicates.

    Returns:
        List of unique listing URLs found across all pages.
    """
    if seen_links is None:
        seen_links = set()

    collected = []
    page_count = 1

    while True:
        extra_headers = {"cookie": "iabbb_accredited_search=true;"}
        response = fetch_page(url, extra_headers=extra_headers)

        if not response:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        page_links = soup.find_all("a", class_=LISTING_LINK_CLASS)

        if not page_links:
            break

        new_links = [
            tag["href"] for tag in page_links
            if tag["href"] not in seen_links
        ]
        collected.extend(new_links)
        seen_links.update(new_links)

        logger.info("Page %d: found %d new links", page_count, len(new_links))

        url = url.replace(f"page={page_count}", f"page={page_count + 1}")
        page_count += 1

    logger.info("Total listings collected: %d", len(collected))
    return collected
