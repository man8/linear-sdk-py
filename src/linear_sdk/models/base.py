"""Base models for PyLinear."""

from datetime import datetime
from typing import Generic, Optional, TypeVar

from pydantic import BaseModel as PydanticBaseModel
from pydantic import ConfigDict, Field

T = TypeVar("T")


class BaseModel(PydanticBaseModel):
    """Base model for all Linear entities."""

    model_config = ConfigDict(
        populate_by_name=True,
        use_enum_values=True,
        validate_assignment=True,
        arbitrary_types_allowed=True,
        str_strip_whitespace=True,
    )

    id: str = Field(..., description="Unique identifier")
    created_at: datetime = Field(..., alias="createdAt", description="Creation timestamp")
    updated_at: datetime = Field(..., alias="updatedAt", description="Last update timestamp")
    archived_at: Optional[datetime] = Field(
        None, alias="archivedAt", description="Archive timestamp",
    )


class Connection(PydanticBaseModel, Generic[T]):
    """Base class for paginated connections."""

    model_config = ConfigDict(populate_by_name=True)

    nodes: list[T] = Field(default_factory=list, description="List of items")
    page_info: "PageInfo" = Field(..., alias="pageInfo", description="Pagination information")


class PageInfo(PydanticBaseModel):
    """Pagination information."""

    has_next_page: bool = Field(
        ..., alias="hasNextPage", description="Whether there are more pages",
    )
    has_previous_page: bool = Field(
        ..., alias="hasPreviousPage", description="Whether there are previous pages",
    )
    start_cursor: Optional[str] = Field(
        None, alias="startCursor", description="Cursor for the first item",
    )
    end_cursor: Optional[str] = Field(
        None, alias="endCursor", description="Cursor for the last item",
    )


class PaginatedResponse(PydanticBaseModel, Generic[T]):
    """Response wrapper for paginated results."""

    data: list[T] = Field(default_factory=list, description="List of items")
    has_next: bool = Field(default=False, description="Whether there are more items")
    next_cursor: Optional[str] = Field(None, description="Cursor for the next page")
    total_count: Optional[int] = Field(None, description="Total number of items (if available)")


# Forward references will be resolved by models/__init__.py
