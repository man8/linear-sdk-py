"""Workflow state operations for PyLinear."""

from __future__ import annotations

from typing import Any

from linear_sdk.exceptions import LinearAPIError, ReadOnlyError
from linear_sdk.models.workflow import WorkflowState, WorkflowStateConnection
from linear_sdk.operations.base import BaseOperation
from linear_sdk.queries.workflow_queries import (
    ARCHIVE_WORKFLOW_STATE_MUTATION,
    CREATE_WORKFLOW_STATE_MUTATION,
    TEAM_WORKFLOW_QUERY,
    UPDATE_WORKFLOW_STATE_MUTATION,
    WORKFLOW_STATE_QUERY,
    WORKFLOW_STATES_QUERY,
    WORKFLOW_TRANSITIONS_QUERY,
)


class WorkflowOperations(BaseOperation[WorkflowState]):
    """Operations for managing workflow states."""

    def get(self, workflow_state_id: str) -> WorkflowState | None:
        """Get a specific workflow state by ID.

        Args:
            workflow_state_id: The workflow state ID

        Returns:
            The workflow state if found, None otherwise
        """
        response = self.client.execute(
            WORKFLOW_STATE_QUERY,
            variables={"id": workflow_state_id},
        )

        data = response.get("data", {})
        if data and data.get("workflowState"):
            return WorkflowState.model_validate(data["workflowState"])
        return None

    def list(
        self,
        filter_params: dict[str, Any] | None = None,
        first: int = 50,
        after: str | None = None,
    ) -> WorkflowStateConnection:
        """List workflow states.

        Args:
            filter_params: Optional filter parameters
            first: Number of items to return (max 250)
            after: Cursor for pagination

        Returns:
            A paginated connection of workflow states
        """
        first = min(first, 250)

        response = self.client.execute(
            WORKFLOW_STATES_QUERY,
            variables={
                "filter": filter_params,
                "first": first,
                "after": after,
            },
        )

        data = response.get("data", {})
        if data and data.get("workflowStates"):
            return WorkflowStateConnection.model_validate(data["workflowStates"])
        return WorkflowStateConnection(nodes=[], page_info={"hasNextPage": False})

    def get_team_workflow(self, team_id: str) -> list[WorkflowState]:
        """Get all workflow states for a team.

        Args:
            team_id: The team ID

        Returns:
            List of workflow states for the team
        """
        response = self.client.execute(
            TEAM_WORKFLOW_QUERY,
            variables={"teamId": team_id},
        )

        data = response.get("data", {})
        if data and data.get("team") and data["team"].get("states"):
            states_data = data["team"]["states"]["nodes"]
            return [WorkflowState.model_validate(state) for state in states_data]
        return []

    def get_workflow_transitions(self, team_id: str) -> dict[str, Any]:
        """Get workflow state transitions for a team.

        Args:
            team_id: The team ID

        Returns:
            Dictionary containing workflow states and their transitions
        """
        response = self.client.execute(
            WORKFLOW_TRANSITIONS_QUERY,
            variables={"teamId": team_id},
        )

        data = response.get("data", {})
        if data and data.get("team"):
            return data["team"]
        return {}

    def create(
        self,
        name: str,
        team_id: str,
        state_type: str,
        color: str | None = None,
        description: str | None = None,
        position: float | None = None,
    ) -> WorkflowState:
        """Create a new workflow state.

        Args:
            name: The state name
            team_id: The team ID
            state_type: The state type (backlog, started, completed, canceled)
            color: Optional hex color
            description: Optional description
            position: Optional position in the workflow

        Returns:
            The created workflow state

        Raises:
            ReadOnlyError: If client is in dry-run mode
            LinearAPIError: If the API request fails
        """
        if self.client.dry_run:
            raise ReadOnlyError("Cannot create workflow state in dry-run mode")

        input_data = {
            "name": name,
            "teamId": team_id,
            "type": state_type,
        }

        if color is not None:
            input_data["color"] = color
        if description is not None:
            input_data["description"] = description
        if position is not None:
            input_data["position"] = position

        response = self.client.execute(
            CREATE_WORKFLOW_STATE_MUTATION,
            variables={"input": input_data},
        )

        data = response.get("data", {})
        if data and data.get("workflowStateCreate"):
            result = data["workflowStateCreate"]
            if result.get("success") and result.get("workflowState"):
                return WorkflowState.model_validate(result["workflowState"])

        raise LinearAPIError("Failed to create workflow state")

    def update(
        self,
        workflow_state_id: str,
        name: str | None = None,
        color: str | None = None,
        description: str | None = None,
        position: float | None = None,
    ) -> WorkflowState:
        """Update a workflow state.

        Args:
            workflow_state_id: The workflow state ID
            name: Optional new name
            color: Optional new hex color
            description: Optional new description
            position: Optional new position

        Returns:
            The updated workflow state

        Raises:
            ReadOnlyError: If client is in dry-run mode
            LinearAPIError: If the API request fails
        """
        if self.client.dry_run:
            raise ReadOnlyError("Cannot update workflow state in dry-run mode")

        input_data = {}
        if name is not None:
            input_data["name"] = name
        if color is not None:
            input_data["color"] = color
        if description is not None:
            input_data["description"] = description
        if position is not None:
            input_data["position"] = position

        if not input_data:
            raise ValueError("At least one field must be provided for update")

        response = self.client.execute(
            UPDATE_WORKFLOW_STATE_MUTATION,
            variables={
                "id": workflow_state_id,
                "input": input_data,
            },
        )

        data = response.get("data", {})
        if data and data.get("workflowStateUpdate"):
            result = data["workflowStateUpdate"]
            if result.get("success") and result.get("workflowState"):
                return WorkflowState.model_validate(result["workflowState"])

        raise LinearAPIError("Failed to update workflow state")

    def archive(self, workflow_state_id: str) -> bool:
        """Archive a workflow state.

        Args:
            workflow_state_id: The workflow state ID

        Returns:
            True if successful

        Raises:
            ReadOnlyError: If client is in dry-run mode
            LinearAPIError: If the API request fails
        """
        if self.client.dry_run:
            raise ReadOnlyError("Cannot archive workflow state in dry-run mode")

        response = self.client.execute(
            ARCHIVE_WORKFLOW_STATE_MUTATION,
            variables={"id": workflow_state_id},
        )

        data = response.get("data", {})
        if data and data.get("workflowStateArchive"):
            result = data["workflowStateArchive"]
            if result.get("success"):
                return True

        raise LinearAPIError("Failed to archive workflow state")
