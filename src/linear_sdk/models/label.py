"""Label models for PyLinear."""

from typing import TYPE_CHECKING, Optional

from pydantic import Field

from linear_sdk.models.base import BaseModel, Connection

if TYPE_CHECKING:
    from linear_sdk.models.user import Team


class Label(BaseModel):
    """Represents a Linear label."""

    name: str = Field(..., description="Label name")
    description: Optional[str] = Field(None, description="Label description")
    color: str = Field(..., description="Label color (hex)")

    # Hierarchy
    parent: Optional["Label"] = Field(None, description="Parent label (for nested labels)")
    children: list["Label"] = Field(default_factory=list, description="Child labels")

    # Relationships
    team: Optional["Team"] = Field(
        None, description="Team this label belongs to (if team-specific)",
    )


class LabelConnection(Connection[Label]):
    """Paginated connection for labels."""



# Forward references will be resolved by models/__init__.py
