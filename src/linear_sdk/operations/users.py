"""User operations for PyLinear."""


from linear_sdk.models.user import User
from linear_sdk.operations.base import BaseOperation


class UserOperations(BaseOperation[User]):
    """Operations for managing Linear users."""

    def get(self, identifier: str, **kwargs) -> User:
        """Get a single user by identifier."""
        # TODO: Implement
        raise NotImplementedError("User.get not yet implemented")

    def list(self, **kwargs) -> list[User]:
        """List users with optional filters."""
        # TODO: Implement
        raise NotImplementedError("User.list not yet implemented")
