"""Pydantic models for Linear entities."""

from linear_sdk.models.base import BaseModel, PaginatedResponse
from linear_sdk.models.comment import (
    Comment,
    CommentConnection,
    CommentCreateInput,
    CommentUpdateInput,
)
from linear_sdk.models.cycle import Cycle, CycleConnection
from linear_sdk.models.issue import Issue, IssueConnection, IssueCreateInput, IssueUpdateInput
from linear_sdk.models.label import Label, LabelConnection
from linear_sdk.models.project import Milestone, MilestoneConnection, Project, ProjectConnection
from linear_sdk.models.relationship import IssueRelation, RelationType
from linear_sdk.models.user import Team, TeamConnection, User, UserConnection
from linear_sdk.models.workflow import WorkflowState, WorkflowStateConnection

__all__ = [
    # Base
    "BaseModel",
    # Comment
    "Comment",
    "CommentConnection",
    "CommentCreateInput",
    "CommentUpdateInput",
    # Cycle
    "Cycle",
    "CycleConnection",
    # Issue
    "Issue",
    "IssueConnection",
    "IssueCreateInput",
    # Relationship
    "IssueRelation",
    "IssueUpdateInput",
    # Label
    "Label",
    "LabelConnection",
    "Milestone",
    "MilestoneConnection",
    "PaginatedResponse",
    # Project
    "Project",
    "ProjectConnection",
    "RelationType",
    "Team",
    "TeamConnection",
    # User & Team
    "User",
    "UserConnection",
    # Workflow
    "WorkflowState",
    "WorkflowStateConnection",
]


# We need to rebuild models to resolve forward references
# But we have to do it in the right order to avoid circular dependency issues
def _rebuild_all_models():
    """Rebuild all models to resolve forward references after all imports."""
    try:
        # Import base models first
        from linear_sdk.models.base import Connection, PageInfo

        # Rebuild in dependency order - start with models that don't reference others
        from linear_sdk.models.workflow import WorkflowState, WorkflowStateConnection
        from linear_sdk.models.label import Label, LabelConnection

        # Then models that reference the basic ones
        from linear_sdk.models.user import User, UserConnection, Team, TeamConnection
        from linear_sdk.models.cycle import Cycle, CycleConnection
        from linear_sdk.models.project import (
            Project,
            ProjectConnection,
            Milestone,
            MilestoneConnection,
        )

        # Then models that reference the more complex ones
        from linear_sdk.models.issue import Issue, IssueConnection
        from linear_sdk.models.comment import Comment, CommentConnection
        from linear_sdk.models.relationship import IssueRelation, RelationType

        # Rebuild in order
        WorkflowState.model_rebuild()
        WorkflowStateConnection.model_rebuild()
        Label.model_rebuild()
        LabelConnection.model_rebuild()
        User.model_rebuild()
        UserConnection.model_rebuild()
        Team.model_rebuild()
        TeamConnection.model_rebuild()
        Cycle.model_rebuild()
        CycleConnection.model_rebuild()
        Project.model_rebuild()
        ProjectConnection.model_rebuild()
        Milestone.model_rebuild()
        MilestoneConnection.model_rebuild()
        Issue.model_rebuild()
        IssueConnection.model_rebuild()
        Comment.model_rebuild()
        CommentConnection.model_rebuild()
        IssueRelation.model_rebuild()
        RelationType.model_rebuild()
        Connection.model_rebuild()
        PageInfo.model_rebuild()

    except Exception:
        # If rebuilding fails, models will rebuild on demand when used
        pass


# Call rebuild after all imports are complete
_rebuild_all_models()
