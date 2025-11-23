"""User and team models for PyLinear."""

from typing import TYPE_CHECKING, Optional

from pydantic import Field

from linear_sdk.models.base import BaseModel, Connection

if TYPE_CHECKING:
    from linear_sdk.models.cycle import Cycle


class User(BaseModel):
    """Represents a Linear user."""

    email: str = Field(..., description="User email address")
    name: str = Field(..., description="User full name")
    display_name: str = Field(..., alias="displayName", description="User display name")
    avatar_url: Optional[str] = Field(None, alias="avatarUrl", description="Avatar URL")

    # Status
    active: bool = Field(default=True, description="Whether the user is active")
    admin: bool = Field(default=False, description="Whether the user is an admin")
    guest: bool = Field(default=False, description="Whether the user is a guest")
    is_me: bool = Field(default=False, alias="isMe", description="Whether this is the current user")

    # Profile
    timezone: Optional[str] = Field(None, description="User timezone")
    description: Optional[str] = Field(None, description="User description/bio")
    status_emoji: Optional[str] = Field(None, alias="statusEmoji", description="Status emoji")
    status_label: Optional[str] = Field(None, alias="statusLabel", description="Status label")
    status_until_at: Optional[str] = Field(
        None, alias="statusUntilAt", description="Status expiry time",
    )

    # Preferences
    disable_reason: Optional[str] = Field(
        None, alias="disableReason", description="Reason for disabling",
    )
    invite_hash: Optional[str] = Field(None, alias="inviteHash", description="Invite hash")

    # Teams
    teams: list["Team"] = Field(default_factory=list, description="Teams the user belongs to")

    # Counts

    created_issue_count: int = Field(
        0,
        alias="createdIssueCount",
        description="Number of created issues",
    )


class UserConnection(Connection[User]):
    """Paginated connection for users."""


class Team(BaseModel):
    """Represents a Linear team."""

    key: str = Field(..., description="Team key (uppercase identifier)")
    name: str = Field(..., description="Team name")
    description: Optional[str] = Field(None, description="Team description")
    icon: Optional[str] = Field(None, description="Team icon")
    color: Optional[str] = Field(None, description="Team color")

    # Settings
    private: bool = Field(default=False, description="Whether the team is private")
    timezone: Optional[str] = Field(None, description="Team timezone")

    # Cycle settings
    cycle_enabled: bool = Field(
        default=True,
        alias="cycleEnabled",
        description="Whether cycles are enabled",
    )
    cycle_start_day: int = Field(0, alias="cycleStartDay", description="Cycle start day (0=Sunday)")
    cycle_duration: int = Field(14, alias="cycleDuration", description="Cycle duration in days")
    cycle_cooldown_time: int = Field(
        0,
        alias="cycleCooldownTime",
        description="Cooldown time between cycles in days",
    )
    cycle_issue_auto_assign_started: bool = Field(
        default=True,
        alias="cycleIssueAutoAssignStarted",
        description="Auto-assign issues when cycle starts",
    )
    cycle_issue_auto_assign_completed: bool = Field(
        default=True,
        alias="cycleIssueAutoAssignCompleted",
        description="Auto-assign issues when cycle completes",
    )
    cycle_lock_to_active: bool = Field(
        default=False,
        alias="cycleLockToActive",
        description="Lock issues to active cycle",
    )

    # Current cycle
    active_cycle: Optional["Cycle"] = Field(
        None,
        alias="activeCycle",
        description="Currently active cycle",
    )

    # Issue settings
    issue_estimation_type: str = Field(
        "notUsed",
        alias="issueEstimationType",
        description="Estimation type",
    )
    issue_estimation_extended: bool = Field(
        default=False,
        alias="issueEstimationExtended",
        description="Extended estimation",
    )
    issue_estimation_allow_zero: bool = Field(
        default=False,
        alias="issueEstimationAllowZero",
        description="Allow zero estimates",
    )
    issue_ordering_no_priority_first: bool = Field(
        default=False,
        alias="issueOrderingNoPriorityFirst",
        description="Show no priority issues first",
    )
    default_issue_estimate: float = Field(
        0.0,
        alias="defaultIssueEstimate",
        description="Default estimate for new issues",
    )

    # Triage settings
    triage_enabled: bool = Field(
        default=False,
        alias="triageEnabled",
        description="Whether triage is enabled",
    )

    # Default templates
    default_template_for_members: Optional[str] = Field(
        None,
        alias="defaultTemplateForMembers",
        description="Default template ID for members",
    )
    default_template_for_non_members: Optional[str] = Field(
        None,
        alias="defaultTemplateForNonMembers",
        description="Default template ID for non-members",
    )

    # Git settings
    git_branch_format: Optional[str] = Field(
        None,
        alias="gitBranchFormat",
        description="Git branch naming format",
    )
    git_linkback_messages_enabled: bool = Field(
        default=True,
        alias="gitLinkbackMessagesEnabled",
        description="Enable git linkback messages",
    )
    git_public_linkback_messages_enabled: bool = Field(
        default=True,
        alias="gitPublicLinkbackMessagesEnabled",
        description="Enable public git linkback messages",
    )

    # Members
    members: list[User] = Field(default_factory=list, description="Team members")

    # Counts
    issue_count: int = Field(0, alias="issueCount", description="Number of issues")


class TeamConnection(Connection[Team]):
    """Paginated connection for teams."""



# Forward references will be resolved by models/__init__.py
