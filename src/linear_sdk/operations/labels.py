"""Label operations for PyLinear."""


from linear_sdk.models.label import Label
from linear_sdk.operations.base import BaseOperation


class LabelOperations(BaseOperation[Label]):
    """Operations for managing Linear labels."""

    def get(self, identifier: str, **kwargs) -> Label:
        """Get a single label by identifier."""
        # TODO: Implement
        raise NotImplementedError("Label.get not yet implemented")

    def list(self, **kwargs) -> list[Label]:
        """List labels with optional filters."""
        # TODO: Implement
        raise NotImplementedError("Label.list not yet implemented")
