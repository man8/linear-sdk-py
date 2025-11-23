"""Authentication handling for PyLinear."""


from linear_sdk.constants import USER_AGENT


class AuthHandler:
    """Handles authentication for Linear API requests."""

    def __init__(self, token: str):
        """Initialize the auth handler.

        Args:
            token: Linear API token
        """
        self._token = token

    def get_headers(self) -> dict[str, str]:
        """Get headers for authenticated requests.

        Returns:
            Dictionary of headers including authorization
        """
        return {
            "Authorization": self._token,
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        }
