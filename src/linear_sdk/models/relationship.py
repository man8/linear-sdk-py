"""Issue relationship models for PyLinear."""

from typing import TYPE_CHECKING, Optional

from pydantic import Field

from linear_sdk.constants import RelationType as RelationTypeEnum
from linear_sdk.models.base import BaseModel

if TYPE_CHECKING:
    from linear_sdk.models.issue import Issue


class IssueRelation(BaseModel):
    """Represents a relationship between two issues."""

    type: RelationTypeEnum = Field(..., description="Type of relationship")

    # Issues
    issue: "Issue" = Field(..., description="Source issue")
    related_issue: "Issue" = Field(..., alias="relatedIssue", description="Related issue")


class RelationType(BaseModel):
    """Represents a type of issue relationship."""

    type: str = Field(..., description="Relationship type identifier")
    name: str = Field(..., description="Human-readable name")
    description: Optional[str] = Field(None, description="Description of the relationship")


# Forward references will be resolved by models/__init__.py
