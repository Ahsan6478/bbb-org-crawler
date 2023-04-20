"""Spider to scrape detailed business information from BBB profile pages.

Extracts structured data, ratings, and business metadata
from individual BBB business profiles.
"""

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


def _extract_bbb_rating(soup):
    """Extract BBB letter rating (e.g. 'A+', 'B-')."""
    tag = soup.find(
        "span",
        class_="dtm-rating bg-gray-40 leading-1 text-blue-brand css-o3tnwk ez39sfa0",
    )
    if tag:
        return tag.text.replace("BBB rating", "").strip()
    return ""


def _extract_customer_rating(soup):
    """Extract customer review rating."""
    tag = soup.find("span", class_="bds-body text-size-70")
    if tag:
        return tag.text.strip()
    return ""


def _extract_website(soup):
    """Extract business website URL."""
    tag = soup.find("a", class_="dtm-url")
    if tag:
        return tag.get("href", "")
    return ""


def _extract_years_in_business(soup):
    """Extract years in business from the profile page."""
    try:
        dom = etree.HTML(str(soup))
        result = dom.xpath(
            "//strong[contains(text(),'Years in Business')]//parent::p/text()"
        )
        if result:
            return result[0].split(":")[1].strip()
    except (IndexError, AttributeError):
        pass
    return ""
