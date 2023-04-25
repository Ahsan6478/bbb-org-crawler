"""Export scraped BBB data to CSV files.

Flattens nested JSON records and exports to CSV with
priority columns (rating, website) positioned early.
"""

import os
import logging

import pandas as pd

from bbb_crawler.exporters.json_flattener import flatten

logger = logging.getLogger(__name__)

PRIORITY_COLUMNS = ["years_in_business", "website", "bbb_rating", "cus_rating"]


def export_to_csv(records, output_dir, filename):
    """Flatten and export business records to CSV.

    Reorders columns so that key business fields (rating, website, etc.)
    appear early in the output.

    Args:
        records: List of business data dicts.
        output_dir: Directory to write the CSV file.
        filename: Base filename (without extension).
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, f"{filename}.csv")

    try:
        flat_data = flatten(records)
        df = pd.DataFrame(flat_data)
        df = _reorder_columns(df)
        df.to_csv(path, index=False, encoding="utf-8")
        logger.info("Exported %d records to %s", len(records), path)
    except Exception:
        logger.exception("Failed to export CSV to %s", path)


def _reorder_columns(df):
    """Move priority columns (rating, website, etc.) to position 8+."""
    columns = list(df.columns)
    insert_at = min(8, len(columns))

    for col in PRIORITY_COLUMNS:
        if col in columns:
            columns.remove(col)
            columns.insert(insert_at, col)
            insert_at += 1

    return df[columns]
