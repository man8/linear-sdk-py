"""Configuration management for PyLinear."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    """Immutable configuration for the Linear client.

    This configuration is frozen after initialization to ensure
    thread safety and prevent accidental modifications.
    """

    # Required settings
    token: str

    # Safety settings
    read_only: bool = True

    # API settings
    api_url: str = "https://api.linear.app/graphql"

    # Request settings
    timeout: int = 30
    max_retries: int = 3
    page_size: int = 50

    # Rate limiting settings
    rate_limit_calls: int = 1000
    rate_limit_period: int = 3600  # 1 hour in seconds

    # Cache settings (optional, for future use)
    enable_cache: bool = False
    cache_ttl: int = 300  # 5 minutes

    def __post_init__(self):
        """Validate configuration after initialization."""
        if not self.token:
            raise ValueError("API token is required")

        if self.timeout <= 0:
            raise ValueError("Timeout must be positive")

        if self.max_retries < 0:
            raise ValueError("Max retries cannot be negative")

        if self.page_size <= 0 or self.page_size > 250:
            raise ValueError("Page size must be between 1 and 250")

        if self.rate_limit_calls <= 0:
            raise ValueError("Rate limit calls must be positive")

        if self.rate_limit_period <= 0:
            raise ValueError("Rate limit period must be positive")
