"""Project operations for PyLinear."""

import builtins

from linear_sdk.models.issue import Issue
from linear_sdk.models.project import Milestone, Project
from linear_sdk.operations.base import BaseOperation


class ProjectOperations(BaseOperation[Project]):
    """Operations for managing Linear projects."""

    def get(self, identifier: str, **kwargs) -> Project:
        """Get a single project by identifier."""
        # TODO: Implement
        raise NotImplementedError("Project.get not yet implemented")

    def list(self, **kwargs) -> list[Project]:
        """List projects with optional filters."""
        # TODO: Implement
        raise NotImplementedError("Project.list not yet implemented")

    def get_issues(self, project_id: str, **kwargs) -> builtins.list[Issue]:
        """Get all issues in a project."""
        # TODO: Implement
        raise NotImplementedError("Project.get_issues not yet implemented")

    def get_milestones(self, project_id: str) -> builtins.list[Milestone]:
        """Get all milestones in a project."""
        # TODO: Implement
        raise NotImplementedError("Project.get_milestones not yet implemented")
