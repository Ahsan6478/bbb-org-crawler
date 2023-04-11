"""Entry point: python -m bbb_crawler"""

import logging
import sys

from bbb_crawler.runner import run

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)

if __name__ == "__main__":
    run()
