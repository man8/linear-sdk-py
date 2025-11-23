"""Type definitions and protocols for PyLinear."""

from typing import Any, Optional, Protocol, TypeVar

from linear_sdk.models.base import BaseModel

# Type variables
T = TypeVar("T")
ModelType = TypeVar("ModelType", bound=BaseModel)


class PaginatedResponse(Protocol[T]):
    """Protocol for paginated responses."""

    nodes: list[T]
    has_next_page: bool
    next_cursor: Optional[str]


class GraphQLResponse(Protocol):
    """Protocol for GraphQL responses."""

    data: Optional[dict[str, Any]]
    errors: Optional[list[dict[str, Any]]]


# Common type aliases
IssueID = str
ProjectID = str
UserID = str
TeamID = str
CycleID = str
LabelID = str
MilestoneID = str

# Filter types
IssueFilter = dict[str, Any]
ProjectFilter = dict[str, Any]
UserFilter = dict[str, Any]

# Date types
DateTimeString = str  # ISO 8601 format
DateString = str  # YYYY-MM-DD format
