"""Comment models for PyLinear."""

from typing import TYPE_CHECKING, Optional

from pydantic import Field

from linear_sdk.models.base import BaseModel, Connection

if TYPE_CHECKING:
    from linear_sdk.models.issue import Issue
    from linear_sdk.models.user import User


class Comment(BaseModel):
    """Represents a comment in Linear."""

    body: str = Field(..., description="Comment content in markdown")
    body_data: Optional[str] = Field(
        None, alias="bodyData", description="Comment content in Prosemirror JSON",
    )

    # Metadata
    edited_at: Optional[str] = Field(
        None, alias="editedAt", description="When the comment was last edited",
    )
    url: str = Field(..., description="Comment URL")

    # Relationships
    issue: Optional["Issue"] = Field(None, description="Issue this comment belongs to")
    user: Optional["User"] = Field(None, description="User who created the comment")
    parent: Optional["Comment"] = Field(None, description="Parent comment if this is a reply")
    children: Optional[list["Comment"]] = Field(None, description="Child comments (replies)")

    # Bot detection
    bot_actor: Optional[dict] = Field(
        None, alias="botActor", description="Bot that created the comment",
    )

    # Reactions
    reaction_data: Optional[list[dict]] = Field(
        None, alias="reactionData", description="Reactions to the comment",
    )

    class Config:
        """Pydantic configuration."""

        populate_by_name = True


class CommentConnection(Connection[Comment]):
    """Paginated connection for comments."""


class CommentCreateInput(BaseModel):
    """Input for creating a comment."""

    body: str = Field(..., description="Comment content in markdown")
    body_data: Optional[str] = Field(
        None, alias="bodyData", description="Comment content in Prosemirror JSON",
    )
    issue_id: str = Field(..., alias="issueId", description="Issue ID to comment on")
    parent_id: Optional[str] = Field(
        None, alias="parentId", description="Parent comment ID for replies",
    )
    display_icon_url: Optional[str] = Field(
        None, alias="displayIconUrl", description="Icon URL for bots",
    )

    class Config:
        """Pydantic configuration."""

        populate_by_name = True


class CommentUpdateInput(BaseModel):
    """Input for updating a comment."""

    body: Optional[str] = Field(None, description="Updated comment content in markdown")
    body_data: Optional[str] = Field(
        None, alias="bodyData", description="Updated comment content in Prosemirror JSON",
    )

    class Config:
        """Pydantic configuration."""

        populate_by_name = True


# Forward references will be resolved by models/__init__.py
