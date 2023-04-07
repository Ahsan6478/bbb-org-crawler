"""Spider to scrape detailed business information from BBB profile pages."""

import json
import logging

from bs4 import BeautifulSoup
from lxml import etree

from bbb_crawler.utils import fetch_page

logger = logging.getLogger(__name__)


def scrape_business_detail(url):
    """Scrape business details from a BBB profile page.

    Extracts structured data (LD+JSON), BBB rating, customer rating,
    website URL, and years in business.

    Args:
        url: BBB business profile URL.

    Returns:
        Dict with business data, or None on failure.
    """
    response = fetch_page(url)
    if not response:
        return None

    soup = BeautifulSoup(response.text, "html.parser")

    ld_json_tag = soup.find("script", {"type": "application/ld+json"})
    if not ld_json_tag:
        logger.warning("No LD+JSON found on %s", url)
        return None

    try:
        business_data = json.loads(ld_json_tag.text)[0]
    except (json.JSONDecodeError, IndexError):
        logger.warning("Failed to parse LD+JSON on %s", url)
        return None

    business_data["bbb_rating"] = _extract_bbb_rating(soup)
    business_data["cus_rating"] = _extract_customer_rating(soup)
    business_data["website"] = _extract_website(soup)
    business_data["years_in_business"] = _extract_years_in_business(soup)

    return business_data
