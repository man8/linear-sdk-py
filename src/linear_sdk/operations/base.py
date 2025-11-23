"""Base operation class for PyLinear."""

import builtins
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any, Generic, TypeVar

if TYPE_CHECKING:
    from linear_sdk.client import LinearClient

T = TypeVar("T")


class BaseOperation(ABC, Generic[T]):
    """Base class for all operations."""

    def __init__(self, client: "LinearClient"):
        """Initialize the operation handler.

        Args:
            client: LinearClient instance
        """
        self.client = client

    @abstractmethod
    def get(self, identifier: str, **kwargs) -> T:
        """Get a single entity by identifier."""

    @abstractmethod
    def list(self, **kwargs) -> list[T]:
        """List entities with optional filters."""

    def iter(self, **kwargs):
        """Iterate over all entities matching the filters.

        This method automatically handles pagination.
        """
        cursor = None
        while True:
            # Get a page of results
            page = self.list(**kwargs, cursor=cursor, limit=50)  # Default page size

            # Yield each item
            yield from page

            # Check if there are more pages
            if hasattr(page, "has_next") and page.has_next:
                cursor = page.next_cursor
            else:
                break

    def _build_filter(self, **kwargs) -> dict[str, Any]:
        """Build a filter dictionary from keyword arguments.

        This method removes None values and converts Python names
        to GraphQL field names (e.g., team_id -> teamId).
        """
        filter_dict = {}

        for key, value in kwargs.items():
            if value is not None:
                # Convert snake_case to camelCase
                graphql_key = self._to_camel_case(key)
                filter_dict[graphql_key] = value

        return filter_dict

    def _to_camel_case(self, snake_str: str) -> str:
        """Convert snake_case to camelCase."""
        components = snake_str.split("_")
        return components[0] + "".join(x.title() for x in components[1:])

    def _extract_nodes(self, response: dict[str, Any], path: builtins.list[str]) -> builtins.list[Any]:
        """Extract nodes from a GraphQL response.

        Args:
            response: GraphQL response dictionary
            path: Path to the connection object (e.g., ["issues"])

        Returns:
            List of nodes from the connection
        """
        data = response.get("data", {})

        # Navigate to the connection object
        current = data
        for key in path:
            current = current.get(key, {})

        # Extract nodes
        return current.get("nodes", [])
