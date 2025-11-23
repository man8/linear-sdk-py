"""
Configuration utilities for PyLinear testing.

This module provides utilities to load configuration from environment
variables or .env files for testing purposes.
"""

import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv


def load_test_config() -> dict:
    """Load test configuration from environment or .env file.

    Returns:
        Dictionary with configuration values
    """
    # Try to load .env file from project root
    env_file = Path(__file__).parent / ".env"
    if env_file.exists():
        load_dotenv(env_file)

    config = {
        "api_key": os.getenv("LINEAR_API_KEY"),
        "api_url": os.getenv("LINEAR_API_URL", "https://api.linear.app/graphql"),
        "dry_run": os.getenv("PYLINEAR_DRY_RUN", "false").lower() == "true",
        "timeout": float(os.getenv("PYLINEAR_TIMEOUT", "30")),
        "rate_limit_calls": int(os.getenv("PYLINEAR_RATE_LIMIT_CALLS", "1200")),
        "rate_limit_period": float(os.getenv("PYLINEAR_RATE_LIMIT_PERIOD", "3600")),
    }

    return config


def get_test_client(dry_run: Optional[bool] = None):
    """Create a configured LinearClient for testing.

    Args:
        dry_run: Override dry_run setting from config

    Returns:
        LinearClient instance
    """
    from linear_sdk import LinearClient

    config = load_test_config()

    if not config["api_key"]:
        raise ValueError("LINEAR_API_KEY not set. Please set it in environment or .env file")

    # Allow dry_run override
    if dry_run is not None:
        config["dry_run"] = dry_run

    return LinearClient(
        api_key=config["api_key"],
        api_url=config["api_url"],
        dry_run=config["dry_run"],
        timeout=config["timeout"],
        rate_limit_calls=config["rate_limit_calls"],
        rate_limit_period=config["rate_limit_period"],
    )


if __name__ == "__main__":
    # Quick test of configuration loading
    print("Loading test configuration...")
    config = load_test_config()

    print("\nConfiguration:")
    for key, value in config.items():
        if key == "api_key" and value:
            # Mask API key for security
            masked = value[:12] + "*" * (len(value) - 12)
            print(f"  {key}: {masked}")
        else:
            print(f"  {key}: {value}")

    if not config["api_key"]:
        print("\nERROR: LINEAR_API_KEY not set!")
        print("Please set it in environment or create a .env file")
