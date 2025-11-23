"""Cycle models for PyLinear."""

from datetime import date, datetime
from typing import TYPE_CHECKING, Optional

from pydantic import Field

from linear_sdk.models.base import BaseModel, Connection

if TYPE_CHECKING:
    from linear_sdk.models.user import Team


class Cycle(BaseModel):
    """Represents a Linear cycle."""

    number: int = Field(..., description="Cycle number")
    name: str = Field(..., description="Cycle name")
    description: Optional[str] = Field(None, description="Cycle description")

    # Dates
    start_date: date = Field(..., alias="startDate", description="Cycle start date")
    end_date: date = Field(..., alias="endDate", description="Cycle end date")

    # Progress
    progress: float = Field(0.0, description="Progress percentage (0-100)")
    scope: float = Field(0.0, description="Total scope in points")
    completed_scope: float = Field(
        0.0, alias="completedScope", description="Completed scope in points",
    )

    # Additional scope tracking
    slack_scope: float = Field(0.0, alias="slackScope", description="Slack scope")
    slack_completed_scope: float = Field(
        0.0, alias="slackCompletedScope", description="Slack completed scope",
    )
    unstarted_issues_count: int = Field(
        0, alias="unstartedIssuesCount", description="Count of unstarted issues",
    )
    started_issues_count: int = Field(
        0, alias="startedIssuesCount", description="Count of started issues",
    )
    completed_issues_count: int = Field(
        0, alias="completedIssuesCount", description="Count of completed issues",
    )
    canceled_issues_count: int = Field(
        0, alias="canceledIssuesCount", description="Count of canceled issues",
    )

    # Status
    is_active: bool = Field(
        default=False,
        alias="isActive",
        description="Whether this is the active cycle",
    )
    is_past: bool = Field(
        default=False,
        alias="isPast",
        description="Whether this cycle is in the past",
    )
    is_future: bool = Field(
        default=False,
        alias="isFuture",
        description="Whether this cycle is in the future",
    )
    is_next: bool = Field(
        default=False, alias="isNext", description="Whether this is the next cycle"
    )
    is_previous: bool = Field(
        default=False,
        alias="isPrevious",
        description="Whether this is the previous cycle",
    )

    # Relationships
    team: "Team" = Field(..., description="Team this cycle belongs to")

    # Counts
    issue_count: int = Field(0, alias="issueCount", description="Number of issues")
    completed_issue_count: int = Field(
        0, alias="completedIssueCount", description="Number of completed issues",
    )

    # Timestamps
    completed_at: Optional[datetime] = Field(
        None, alias="completedAt", description="When the cycle was completed",
    )


class CycleConnection(Connection[Cycle]):
    """Paginated connection for cycles."""



# Forward references will be resolved by models/__init__.py
