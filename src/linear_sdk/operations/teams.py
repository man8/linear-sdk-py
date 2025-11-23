"""Team operations for PyLinear."""


from linear_sdk.models.user import Team
from linear_sdk.operations.base import BaseOperation


class TeamOperations(BaseOperation[Team]):
    """Operations for managing Linear teams."""

    def get(self, identifier: str, **kwargs) -> Team:
        """Get a single team by identifier."""
        # TODO: Implement
        raise NotImplementedError("Team.get not yet implemented")

    def list(self, **kwargs) -> list[Team]:
        """List teams with optional filters."""
        # TODO: Implement
        raise NotImplementedError("Team.list not yet implemented")
