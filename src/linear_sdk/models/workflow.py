"""Workflow state models for PyLinear."""

from typing import TYPE_CHECKING, Optional

from pydantic import Field

from linear_sdk.models.base import BaseModel, Connection

if TYPE_CHECKING:
    from linear_sdk.models.user import Team


class WorkflowState(BaseModel):
    """Represents a workflow state in Linear."""

    name: str = Field(..., description="State name")
    description: Optional[str] = Field(None, description="State description")
    color: str = Field(..., description="State color (hex)")
    type: str = Field(..., description="State type (e.g., backlog, started, completed, canceled)")

    # Position
    position: float = Field(..., description="Position in the workflow")

    # Relationships
    team: Optional["Team"] = Field(None, description="Team this state belongs to")


class WorkflowStateConnection(Connection[WorkflowState]):
    """Paginated connection for workflow states."""



# Forward references will be resolved by models/__init__.py
