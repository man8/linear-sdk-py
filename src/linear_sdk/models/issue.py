"""Issue models for PyLinear."""

from datetime import date, datetime
from typing import TYPE_CHECKING, Optional

from pydantic import (
    BaseModel as PydanticBaseModel,
)
from pydantic import (
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

from linear_sdk.constants import IssuePriority
from linear_sdk.models.base import BaseModel, Connection

if TYPE_CHECKING:
    from linear_sdk.models.cycle import Cycle
    from linear_sdk.models.label import Label
    from linear_sdk.models.project import Milestone, Project
    from linear_sdk.models.user import Team, User
    from linear_sdk.models.workflow import WorkflowState


class Issue(BaseModel):
    """Represents a Linear issue."""

    # Basic fields
    identifier: str = Field(..., description="Issue identifier (e.g., EX-1234)")
    title: str = Field(..., description="Issue title")
    description: Optional[str] = Field(None, description="Issue description in Markdown")
    url: str = Field(..., description="Linear URL for the issue")
    branch_name: Optional[str] = Field(None, alias="branchName", description="Git branch name")

    # State and priority
    priority: int = Field(IssuePriority.NO_PRIORITY, description="Priority level (0-4)")
    priority_label: Optional[str] = Field(
        None, alias="priorityLabel", description="Priority label text",
    )
    state: "WorkflowState" = Field(..., description="Current workflow state")

    # Estimates and dates
    estimate: Optional[float] = Field(None, description="Estimate in points")
    started_at: Optional[datetime] = Field(None, alias="startedAt", description="When work started")
    completed_at: Optional[datetime] = Field(
        None, alias="completedAt", description="When completed",
    )
    canceled_at: Optional[datetime] = Field(None, alias="canceledAt", description="When canceled")
    due_date: Optional[date] = Field(None, alias="dueDate", description="Due date")

    # SLA and timing
    sla_started_at: Optional[datetime] = Field(
        None, alias="slaStartedAt", description="When SLA started",
    )
    sla_breaches_at: Optional[datetime] = Field(
        None, alias="slaBreachesAt", description="When SLA breaches",
    )

    # Triage
    trashed: Optional[bool] = Field(default=False, description="Whether the issue is in trash")
    triaged_at: Optional[datetime] = Field(None, alias="triagedAt", description="When triaged")

    # Sort order
    sort_order: Optional[float] = Field(None, alias="sortOrder", description="Sort order position")

    # Previous identifiers (for tracking renames)
    previous_identifiers: list[str] = Field(
        default_factory=list,
        alias="previousIdentifiers",
        description="Previous identifiers",
    )

    # Relationships (forward references)
    assignee: Optional["User"] = Field(None, description="Assigned user")
    creator: Optional["User"] = Field(None, description="User who created the issue")
    team: "Team" = Field(..., description="Team this issue belongs to")
    project: Optional["Project"] = Field(None, description="Project this issue belongs to")
    milestone: Optional["Milestone"] = Field(None, description="Milestone this issue belongs to")
    parent: Optional["Issue"] = Field(None, description="Parent issue")
    labels: list["Label"] = Field(default_factory=list, description="Applied labels")
    subscribers: list["User"] = Field(
        default_factory=list, description="Users subscribed to this issue",
    )

    # Cycle relationship
    cycle: Optional["Cycle"] = Field(None, description="Cycle this issue belongs to")

    # Customer info
    customer_ticket_count: int = Field(
        0, alias="customerTicketCount", description="Number of customer tickets",
    )

    @field_validator("priority")
    @classmethod
    def validate_priority(cls, v: int) -> int:
        """Ensure priority is within valid range."""
        if v not in range(5):  # 0-4
            raise ValueError(f"Priority must be between 0 and 4, got {v}")
        return v

    @model_validator(mode="after")
    def validate_dates(self) -> "Issue":
        """Validate date relationships."""
        if self.completed_at and self.started_at and self.completed_at < self.started_at:
            raise ValueError("completed_at cannot be before started_at")

        if self.canceled_at and self.started_at and self.canceled_at < self.started_at:
            raise ValueError("canceled_at cannot be before started_at")

        return self


class IssueConnection(Connection[Issue]):
    """Paginated connection for issues."""


class IssueCreateInput(PydanticBaseModel):
    """Input for creating an issue."""

    model_config = ConfigDict(populate_by_name=True)

    title: str = Field(..., description="Issue title")
    description: Optional[str] = Field(None, description="Issue description in Markdown")
    team_id: str = Field(..., alias="teamId", description="Team ID")

    # Optional fields
    assignee_id: Optional[str] = Field(None, alias="assigneeId", description="Assignee user ID")
    priority: Optional[int] = Field(None, description="Priority (0-4)")
    estimate: Optional[float] = Field(None, description="Estimate in points")
    due_date: Optional[date] = Field(None, alias="dueDate", description="Due date")

    # Relationships
    project_id: Optional[str] = Field(None, alias="projectId", description="Project ID")
    milestone_id: Optional[str] = Field(None, alias="milestoneId", description="Milestone ID")
    parent_id: Optional[str] = Field(None, alias="parentId", description="Parent issue ID")
    label_ids: list[str] = Field(default_factory=list, alias="labelIds", description="Label IDs")

    # State
    state_id: Optional[str] = Field(None, alias="stateId", description="Workflow state ID")


class IssueUpdateInput(PydanticBaseModel):
    """Input for updating an issue."""

    model_config = ConfigDict(populate_by_name=True)

    title: Optional[str] = Field(None, description="Issue title")
    description: Optional[str] = Field(None, description="Issue description in Markdown")

    # Optional fields
    assignee_id: Optional[str] = Field(None, alias="assigneeId", description="Assignee user ID")
    priority: Optional[int] = Field(None, description="Priority (0-4)")
    estimate: Optional[float] = Field(None, description="Estimate in points")
    due_date: Optional[date] = Field(None, alias="dueDate", description="Due date")

    # Relationships
    project_id: Optional[str] = Field(None, alias="projectId", description="Project ID")
    milestone_id: Optional[str] = Field(None, alias="milestoneId", description="Milestone ID")
    parent_id: Optional[str] = Field(None, alias="parentId", description="Parent issue ID")
    label_ids: Optional[list[str]] = Field(None, alias="labelIds", description="Label IDs")

    # State
    state_id: Optional[str] = Field(None, alias="stateId", description="Workflow state ID")


# Forward references will be resolved by models/__init__.py
