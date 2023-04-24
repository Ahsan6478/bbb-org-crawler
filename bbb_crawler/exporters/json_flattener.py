"""Flatten nested JSON structures into flat dictionaries.

Recursively converts nested dicts and lists into single-level
dictionaries with underscore-separated compound keys.
"""

import logging

logger = logging.getLogger(__name__)


def flatten(json_data):
    """Flatten a JSON object or list of objects into flat dicts.

    Args:
        json_data: A dict or list of dicts to flatten.

    Returns:
        List of flat dictionaries with compound underscore-separated keys.
    """
    if isinstance(json_data, list):
        return [_flatten_object(obj) for obj in json_data if isinstance(obj, dict)]
    elif isinstance(json_data, dict):
        return [_flatten_object(json_data)]
    return []


def _flatten_object(obj):
    """Flatten a single dict recursively."""
    result = {}
    for key, value in obj.items():
        if isinstance(value, dict):
            result.update(_flatten_dict(key, value))
        elif isinstance(value, list):
            result.update(_flatten_list(key, value))
        else:
            result[key] = value
    return result


def _flatten_dict(prefix, data):
    """Recursively flatten a nested dictionary."""
    result = {}
    for key, value in data.items():
        full_key = f"{prefix}_{key}"
        if isinstance(value, dict):
            result.update(_flatten_dict(full_key, value))
        elif isinstance(value, list):
            result.update(_flatten_list(full_key, value))
        else:
            result[full_key] = value
    return result


def _flatten_list(prefix, data):
    """Flatten a list, using index-based keys."""
    result = {}
    for idx, value in enumerate(data):
        full_key = f"{prefix}_{idx}"
        if isinstance(value, dict):
            result.update(_flatten_dict(full_key, value))
        elif isinstance(value, list):
            result.update(_flatten_list(full_key, value))
        else:
            result[full_key] = value
    return result
