"""Utility functions for PyLinear."""

import re
from datetime import date, datetime
from typing import Any, Optional


def parse_datetime(dt_string: Optional[str]) -> Optional[datetime]:
    """Parse an ISO 8601 datetime string."""
    if not dt_string:
        return None

    # Handle various ISO 8601 formats
    try:
        # Try with timezone
        return datetime.fromisoformat(dt_string.replace("Z", "+00:00"))
    except ValueError:
        # Try without timezone
        return datetime.fromisoformat(dt_string)


def format_datetime(dt: Optional[datetime]) -> Optional[str]:
    """Format a datetime to ISO 8601 string."""
    if not dt:
        return None
    return dt.isoformat()


def parse_date(date_string: Optional[str]) -> Optional[date]:
    """Parse a date string in YYYY-MM-DD format."""
    if not date_string:
        return None
    return date.fromisoformat(date_string)


def format_date(d: Optional[date]) -> Optional[str]:
    """Format a date to YYYY-MM-DD string."""
    if not d:
        return None
    return d.isoformat()


def clean_dict(d: dict[str, Any]) -> dict[str, Any]:
    """Remove None values from a dictionary."""
    return {k: v for k, v in d.items() if v is not None}


def extract_id_from_identifier(identifier: str) -> Optional[str]:
    """Extract Linear ID from an issue identifier (e.g., EX-1234)."""
    # This is a placeholder - in reality, we'd need to query Linear
    # to convert identifiers to IDs
    return identifier


def is_valid_identifier(identifier: str) -> bool:
    """Check if a string is a valid Linear issue identifier."""
    # Linear identifiers are typically PREFIX-NUMBER
    pattern = r"^[A-Z]+-\d+$"
    return bool(re.match(pattern, identifier))


def chunk_list(lst: list[Any], chunk_size: int) -> list[list[Any]]:
    """Split a list into chunks of specified size."""
    return [lst[i : i + chunk_size] for i in range(0, len(lst), chunk_size)]


def merge_filters(*filters: dict[str, Any]) -> dict[str, Any]:
    """Merge multiple filter dictionaries."""
    result = {}
    for f in filters:
        result.update(f)
    return result
