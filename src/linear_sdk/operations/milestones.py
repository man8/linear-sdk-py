"""Milestone operations for PyLinear."""

from datetime import date
from typing import Any, Optional

from linear_sdk.exceptions import LinearAPIError, ReadOnlyError
from linear_sdk.models.issue import IssueConnection
from linear_sdk.models.project import Milestone, MilestoneConnection
from linear_sdk.operations.base import BaseOperation
from linear_sdk.queries.milestone_queries import (
    CREATE_MILESTONE_MUTATION,
    DELETE_MILESTONE_MUTATION,
    MILESTONE_QUERY,
    MILESTONE_WITH_ISSUES_QUERY,
    PROJECT_MILESTONES_QUERY,
    UPDATE_MILESTONE_MUTATION,
)


class MilestoneOperations(BaseOperation[Milestone]):
    """Operations for managing project milestones."""

    def get(self, milestone_id: str) -> Optional[Milestone]:
        """Get a specific milestone by ID.

        Args:
            milestone_id: The milestone ID

        Returns:
            The milestone if found, None otherwise
        """
        response = self.client.execute(MILESTONE_QUERY, variables={"id": milestone_id})

        data = response.get("data", {})
        if data and data.get("milestone"):
            return Milestone.model_validate(data["milestone"])
        return None

    def list(self, **kwargs) -> list[Milestone]:
        """List milestones.

        Note: Milestones in Linear are always associated with projects.
        Use list_by_project() to list milestones for a specific project.

        Args:
            **kwargs: Unused, required by base class

        Returns:
            Empty list as milestones don't have a general list endpoint
        """
        # Milestones don't have a general list endpoint in Linear API
        # They're always associated with projects
        return []

    def get_with_issues(
        self,
        milestone_id: str,
        issues_first: int = 50,
        issues_after: Optional[str] = None,
    ) -> Optional[dict[str, Any]]:
        """Get a milestone with its issues.

        Args:
            milestone_id: The milestone ID
            issues_first: Number of issues to fetch (max 250)
            issues_after: Cursor for issue pagination

        Returns:
            Dictionary containing milestone and paginated issues
        """
        issues_first = min(issues_first, 250)

        response = self.client.execute(
            MILESTONE_WITH_ISSUES_QUERY,
            variables={
                "id": milestone_id,
                "issuesFirst": issues_first,
                "issuesAfter": issues_after,
            },
        )

        data = response.get("data", {})
        if data and data.get("milestone"):
            milestone_data = data["milestone"]
            milestone = Milestone.model_validate(milestone_data)
            issues = None

            if "issues" in milestone_data:
                issues = IssueConnection.model_validate(milestone_data["issues"])

            return {
                "milestone": milestone,
                "issues": issues,
            }
        return None

    def list_by_project(
        self,
        project_id: str,
        first: int = 50,
        after: Optional[str] = None,
        include_archived: bool = False,
    ) -> MilestoneConnection:
        """List milestones for a project.

        Args:
            project_id: The project ID
            first: Number of items to return (max 250)
            after: Cursor for pagination
            include_archived: Whether to include archived milestones

        Returns:
            A paginated connection of milestones
        """
        first = min(first, 250)

        response = self.client.execute(
            PROJECT_MILESTONES_QUERY,
            variables={
                "projectId": project_id,
                "first": first,
                "after": after,
                "includeArchived": include_archived,
            },
        )

        data = response.get("data", {})
        if data and data.get("project") and data["project"].get("milestones"):
            return MilestoneConnection.model_validate(data["project"]["milestones"])
        return MilestoneConnection(nodes=[], page_info={"hasNextPage": False})

    def create(
        self,
        name: str,
        project_id: str,
        description: Optional[str] = None,
        target_date: Optional[date] = None,
        sort_order: Optional[float] = None,
    ) -> Milestone:
        """Create a new milestone.

        Args:
            name: The milestone name
            project_id: The project ID
            description: Optional description
            target_date: Optional target completion date
            sort_order: Optional sort order

        Returns:
            The created milestone

        Raises:
            ReadOnlyError: If client is in dry-run mode
            LinearAPIError: If the API request fails
        """
        if self.client.dry_run:
            raise ReadOnlyError("Cannot create milestone in dry-run mode")

        input_data = {
            "name": name,
            "projectId": project_id,
        }

        if description is not None:
            input_data["description"] = description
        if target_date is not None:
            input_data["targetDate"] = target_date.isoformat()
        if sort_order is not None:
            input_data["sortOrder"] = sort_order

        response = self.client.execute(CREATE_MILESTONE_MUTATION, variables={"input": input_data})

        data = response.get("data", {})
        if data and data.get("milestoneCreate"):
            result = data["milestoneCreate"]
            if result.get("success") and result.get("milestone"):
                return Milestone.model_validate(result["milestone"])

        raise LinearAPIError("Failed to create milestone")

    def update(
        self,
        milestone_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None,
        target_date: Optional[date] = None,
        sort_order: Optional[float] = None,
    ) -> Milestone:
        """Update a milestone.

        Args:
            milestone_id: The milestone ID
            name: Optional new name
            description: Optional new description
            target_date: Optional new target date
            sort_order: Optional new sort order

        Returns:
            The updated milestone

        Raises:
            ReadOnlyError: If client is in dry-run mode
            LinearAPIError: If the API request fails
        """
        if self.client.dry_run:
            raise ReadOnlyError("Cannot update milestone in dry-run mode")

        input_data = {}
        if name is not None:
            input_data["name"] = name
        if description is not None:
            input_data["description"] = description
        if target_date is not None:
            input_data["targetDate"] = target_date.isoformat()
        if sort_order is not None:
            input_data["sortOrder"] = sort_order

        if not input_data:
            raise ValueError("At least one field must be provided for update")

        response = self.client.execute(
            UPDATE_MILESTONE_MUTATION, variables={"id": milestone_id, "input": input_data},
        )

        data = response.get("data", {})
        if data and data.get("milestoneUpdate"):
            result = data["milestoneUpdate"]
            if result.get("success") and result.get("milestone"):
                return Milestone.model_validate(result["milestone"])

        raise LinearAPIError("Failed to update milestone")

    def delete(self, milestone_id: str) -> bool:
        """Delete a milestone.

        Args:
            milestone_id: The milestone ID

        Returns:
            True if successful

        Raises:
            ReadOnlyError: If client is in dry-run mode
            LinearAPIError: If the API request fails
        """
        if self.client.dry_run:
            raise ReadOnlyError("Cannot delete milestone in dry-run mode")

        response = self.client.execute(DELETE_MILESTONE_MUTATION, variables={"id": milestone_id})

        data = response.get("data", {})
        if data and data.get("milestoneDelete"):
            result = data["milestoneDelete"]
            if result.get("success"):
                return True

        raise LinearAPIError("Failed to delete milestone")
