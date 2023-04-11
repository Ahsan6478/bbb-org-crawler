"""Main crawler runner that orchestrates the BBB scraping pipeline.

Provides functions to:
- Collect metadata (entity IDs, states)
- Crawl listing URLs across states
- Scrape business details
- Export results to CSV
"""

import json
import os
import logging

from bbb_crawler.config import OUTPUT_DIR, OUTPUT_FILENAME, SEARCH_URL
from bbb_crawler.spiders.metadata_spider import fetch_entity_ids, fetch_states
from bbb_crawler.spiders.listing_spider import fetch_listings
from bbb_crawler.spiders.detail_spider import scrape_business_detail
from bbb_crawler.exporters.csv_exporter import export_to_csv

logger = logging.getLogger(__name__)


def _build_search_url(entity_id, state):
    """Build a BBB search URL for a given entity and state."""
    return (
        f"{SEARCH_URL}?find_country=USA"
        f"&filter_category={entity_id}"
        f"&find_entity=60226-000"
        f"&find_text=Collections%20Agencies"
        f"&find_type=Category"
        f"&page=1"
        f"&sort=Relevance"
        f"&filter_state={state}"
    )


def _load_progress(filepath):
    """Load previously saved data from a JSON file."""
    if os.path.exists(filepath):
        try:
            with open(filepath, "r") as f:
                return json.loads(f.read())
        except (json.JSONDecodeError, IOError):
            pass
    return []


def _save_progress(data, filepath):
    """Save data to a JSON file for crash recovery."""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w") as f:
        f.write(json.dumps(data))


def crawl_state(state, entity_ids, seen_links, all_records):
    """Crawl all listings for a given state across all entity categories.

    Args:
        state: US state code to filter by.
        entity_ids: List of BBB entity category IDs.
        seen_links: Set of already-visited listing URLs.
        all_records: List to append scraped records to.
    """
    for entity_id in entity_ids:
        url = _build_search_url(entity_id, state)
        listing_urls = fetch_listings(url, seen_links=seen_links)

        if not listing_urls:
            continue

        for listing_url in listing_urls:
            record = scrape_business_detail(listing_url)
            if record:
                all_records.append(record)

        logger.info(
            "State %s, entity %s: %d records so far",
            state, entity_id, len(all_records),
        )


def run():
    """Execute the full BBB crawling pipeline."""
    logger.info("Starting BBB crawler")

    data_path = os.path.join(OUTPUT_DIR, f"{OUTPUT_FILENAME}.json")
    links_path = os.path.join(OUTPUT_DIR, f"{OUTPUT_FILENAME}_links.json")

    all_records = _load_progress(data_path)
    seen_links = set(_load_progress(links_path))

    states = fetch_states()
    entity_ids = fetch_entity_ids()

    if not states or not entity_ids:
        logger.error("Failed to fetch states or entity IDs")
        return []

    logger.info("Crawling %d states x %d categories", len(states), len(entity_ids))

    for state in states:
        crawl_state(state, entity_ids, seen_links, all_records)
        _save_progress(all_records, data_path)
        _save_progress(list(seen_links), links_path)

    valid_records = [r for r in all_records if r is not None]
    export_to_csv(valid_records, OUTPUT_DIR, OUTPUT_FILENAME)

    logger.info("Crawler finished. %d records exported.", len(valid_records))
    return valid_records
