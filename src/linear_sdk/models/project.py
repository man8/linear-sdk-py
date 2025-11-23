"""Project and milestone models for PyLinear."""

from datetime import date, datetime
from typing import TYPE_CHECKING, Any, Optional

from pydantic import Field, model_validator

from linear_sdk.models.base import BaseModel, Connection

if TYPE_CHECKING:
    from linear_sdk.models.label import Label
    from linear_sdk.models.user import Team, User


class Project(BaseModel):
    """Represents a Linear project."""

    name: str = Field(..., description="Project name")
    description: Optional[str] = Field(None, description="Project description in Markdown")
    url: str = Field(..., description="Linear URL for the project")
    state: str = Field(..., description="Project state")

    # Dates
    start_date: Optional[date] = Field(None, alias="startDate", description="Project start date")
    target_date: Optional[date] = Field(None, alias="targetDate", description="Project target date")
    completed_at: Optional[datetime] = Field(
        None, alias="completedAt", description="When project was completed",
    )
    canceled_at: Optional[datetime] = Field(
        None, alias="canceledAt", description="When project was canceled",
    )
    started_at: Optional[datetime] = Field(
        None, alias="startedAt", description="When project work started",
    )

    # Progress
    progress: float = Field(0.0, description="Progress percentage (0-100)")
    scope: float = Field(0.0, description="Total scope in points")
    completed_scope: float = Field(
        0.0, alias="completedScope", description="Completed scope in points",
    )
    slack_started_scope: float = Field(
        0.0, alias="slackStartedScope", description="Slack started scope",
    )
    slack_completed_scope: float = Field(
        0.0, alias="slackCompletedScope", description="Slack completed scope",
    )
    issue_count_history: list[dict[str, Any]] = Field(
        default_factory=list, alias="issueCountHistory", description="Historical issue count data",
    )

    # Relationships
    lead: Optional["User"] = Field(None, description="Project lead")
    team: "Team" = Field(..., description="Team this project belongs to")
    milestones: list["Milestone"] = Field(default_factory=list, description="Project milestones")
    labels: list["Label"] = Field(default_factory=list, description="Project labels")
    members: list["User"] = Field(default_factory=list, description="Project members")

    # Counts
    issue_count: int = Field(0, alias="issueCount", description="Number of issues")
    completed_issue_count: int = Field(
        0, alias="completedIssueCount", description="Number of completed issues",
    )

    # Settings
    auto_archive_in: int = Field(
        -1, alias="autoArchiveIn", description="Auto-archive after days (-1 = disabled)",
    )
    sort_order: float = Field(0.0, alias="sortOrder", description="Sort order")

    # Status updates
    status_update: Optional[dict[str, Any]] = Field(
        None, alias="statusUpdate", description="Latest status update",
    )
    last_status_update_at: Optional[datetime] = Field(
        None, alias="lastStatusUpdateAt", description="When last status update was posted",
    )

    @model_validator(mode="after")
    def validate_dates(self) -> "Project":
        """Validate date relationships."""
        if self.target_date and self.start_date and self.target_date < self.start_date:
            raise ValueError("target_date cannot be before start_date")
        return self


class ProjectConnection(Connection[Project]):
    """Paginated connection for projects."""



class Milestone(BaseModel):
    """Represents a project milestone."""

    name: str = Field(..., description="Milestone name")
    description: Optional[str] = Field(None, description="Milestone description")

    # Dates
    target_date: Optional[date] = Field(
        None, alias="targetDate", description="Target completion date",
    )

    # Progress
    progress: float = Field(0.0, description="Progress percentage (0-100)")
    scope: float = Field(0.0, description="Total scope in points")
    completed_scope: float = Field(
        0.0, alias="completedScope", description="Completed scope in points",
    )

    # Relationships
    project: "Project" = Field(..., description="Project this milestone belongs to")

    # Counts
    issue_count: int = Field(0, alias="issueCount", description="Number of issues")
    completed_issue_count: int = Field(
        0, alias="completedIssueCount", description="Number of completed issues",
    )


class MilestoneConnection(Connection[Milestone]):
    """Paginated connection for milestones."""



# Forward references will be resolved by models/__init__.py
