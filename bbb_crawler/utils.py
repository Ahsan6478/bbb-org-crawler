"""Utility functions for the BBB crawler."""

import random
import logging
import time

import requests

from bbb_crawler.config import USER_AGENTS, REQUEST_TIMEOUT, MAX_RETRIES, RETRY_DELAY

logger = logging.getLogger(__name__)


def get_random_headers():
    """Return request headers with a random user agent."""
    return {"User-Agent": random.choice(USER_AGENTS)}


def fetch_page(url, max_retries=MAX_RETRIES, extra_headers=None):
    """Fetch a URL with automatic retry on failure.

    Args:
        url: The URL to fetch.
        max_retries: Maximum number of retry attempts.
        extra_headers: Additional headers to merge with defaults.

    Returns:
        A requests.Response object, or None if all retries fail.
    """
    headers = get_random_headers()
    if extra_headers:
        headers.update(extra_headers)

    for attempt in range(max_retries):
        try:
            response = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)

            if response.status_code == 200:
                return response

            if response.status_code == 502:
                logger.warning("502 on %s, retrying (%d/%d)", url, attempt + 1, max_retries)
                time.sleep(RETRY_DELAY)
                continue

            if response.status_code == 404:
                logger.warning("404 Not Found: %s", url)
                return None

            if response.status_code == 500:
                logger.warning("500 on %s, waiting before retry", url)
                time.sleep(RETRY_DELAY * 5)
                continue

            logger.warning("Status %d on %s", response.status_code, url)
            return None

        except requests.RequestException:
            logger.exception("Request failed for %s (attempt %d)", url, attempt + 1)
            time.sleep(RETRY_DELAY)

    logger.error("All retries exhausted for %s", url)
    return None
