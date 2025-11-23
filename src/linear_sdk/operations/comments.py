"""Comment operations for PyLinear."""

from typing import Any, Optional

from linear_sdk.exceptions import LinearAPIError, ReadOnlyError
from linear_sdk.models.comment import (
    Comment,
    CommentConnection,
    CommentCreateInput,
    CommentUpdateInput,
)
from linear_sdk.operations.base import BaseOperation
from linear_sdk.queries.comment_queries import (
    COMMENT_QUERY,
    COMMENT_WITH_REPLIES_QUERY,
    CREATE_COMMENT_MUTATION,
    DELETE_COMMENT_MUTATION,
    ISSUE_COMMENTS_QUERY,
    UPDATE_COMMENT_MUTATION,
)


class CommentOperations(BaseOperation[Comment]):
    """Operations for managing comments."""

    def get(self, comment_id: str) -> Optional[Comment]:
        """Get a specific comment by ID.

        Args:
            comment_id: The comment ID

        Returns:
            The comment if found, None otherwise
        """
        response = self.client.execute(COMMENT_QUERY, variables={"id": comment_id})

        data = response.get("data", {})
        if data and data.get("comment"):
            return Comment.model_validate(data["comment"])
        return None

    def list(self, **kwargs) -> list[Comment]:
        """List comments.

        Note: Comments in Linear are always associated with issues.
        Use list_issue_comments() to list comments for a specific issue.

        Args:
            **kwargs: Unused, required by base class

        Returns:
            Empty list as comments don't have a general list endpoint
        """
        # Comments don't have a general list endpoint in Linear API
        # They're always associated with issues
        return []

    def get_with_replies(
        self,
        comment_id: str,
        first: int = 50,
        after: Optional[str] = None,
    ) -> Optional[dict[str, Any]]:
        """Get a comment with its replies.

        Args:
            comment_id: The comment ID
            first: Number of replies to fetch (max 250)
            after: Cursor for reply pagination

        Returns:
            Dictionary containing comment and paginated replies
        """
        first = min(first, 250)

        response = self.client.execute(
            COMMENT_WITH_REPLIES_QUERY,
            variables={
                "id": comment_id,
                "first": first,
                "after": after,
            },
        )

        data = response.get("data", {})
        if data and data.get("comment"):
            comment_data = data["comment"]
            comment = Comment.model_validate(comment_data)
            replies = None

            if "children" in comment_data:
                replies = CommentConnection.model_validate(comment_data["children"])

            return {
                "comment": comment,
                "replies": replies,
            }
        return None

    def list_issue_comments(
        self,
        issue_id: str,
        first: int = 50,
        after: Optional[str] = None,
        include_archived: bool = False,
        order_by: Optional[str] = None,
    ) -> CommentConnection:
        """List comments for an issue.

        Args:
            issue_id: The issue ID
            first: Number of items to return (max 250)
            after: Cursor for pagination
            include_archived: Whether to include archived comments
            order_by: Order by field (e.g., "createdAt", "updatedAt")

        Returns:
            A paginated connection of comments
        """
        first = min(first, 250)

        variables = {
            "issueId": issue_id,
            "first": first,
            "after": after,
            "includeArchived": include_archived,
        }

        if order_by:
            variables["orderBy"] = order_by

        response = self.client.execute(ISSUE_COMMENTS_QUERY, variables=variables)

        data = response.get("data", {})
        if data and data.get("issue") and data["issue"].get("comments"):
            return CommentConnection.model_validate(data["issue"]["comments"])
        return CommentConnection(nodes=[], page_info={"hasNextPage": False})

    def create(
        self,
        issue_id: str,
        body: str,
        body_data: Optional[str] = None,
        parent_id: Optional[str] = None,
        display_icon_url: Optional[str] = None,
    ) -> Comment:
        """Create a new comment.

        Args:
            issue_id: The issue ID to comment on
            body: Comment content in markdown
            body_data: Optional comment content in Prosemirror JSON
            parent_id: Optional parent comment ID for replies
            display_icon_url: Optional icon URL for bots

        Returns:
            The created comment

        Raises:
            ReadOnlyError: If client is in dry-run mode
            LinearAPIError: If the API request fails
        """
        if self.client.dry_run:
            raise ReadOnlyError("Cannot create comment in dry-run mode")

        input_data = CommentCreateInput(
            issue_id=issue_id,
            body=body,
            body_data=body_data,
            parent_id=parent_id,
            display_icon_url=display_icon_url,
        )

        response = self.client.execute(
            CREATE_COMMENT_MUTATION,
            variables={"input": input_data.model_dump(by_alias=True, exclude_none=True)},
        )

        data = response.get("data", {})
        if data and data.get("commentCreate"):
            result = data["commentCreate"]
            if result.get("success") and result.get("comment"):
                return Comment.model_validate(result["comment"])

        raise LinearAPIError("Failed to create comment")

    def update(
        self,
        comment_id: str,
        body: Optional[str] = None,
        body_data: Optional[str] = None,
    ) -> Comment:
        """Update a comment.

        Args:
            comment_id: The comment ID
            body: Optional updated comment content in markdown
            body_data: Optional updated comment content in Prosemirror JSON

        Returns:
            The updated comment

        Raises:
            ReadOnlyError: If client is in dry-run mode
            LinearAPIError: If the API request fails
        """
        if self.client.dry_run:
            raise ReadOnlyError("Cannot update comment in dry-run mode")

        input_data = CommentUpdateInput(
            body=body,
            body_data=body_data,
        )

        # Ensure at least one field is provided
        if not body and not body_data:
            raise ValueError("At least one field (body or body_data) must be provided for update")

        response = self.client.execute(
            UPDATE_COMMENT_MUTATION,
            variables={
                "id": comment_id,
                "input": input_data.model_dump(by_alias=True, exclude_none=True),
            },
        )

        data = response.get("data", {})
        if data and data.get("commentUpdate"):
            result = data["commentUpdate"]
            if result.get("success") and result.get("comment"):
                return Comment.model_validate(result["comment"])

        raise LinearAPIError("Failed to update comment")

    def delete(self, comment_id: str) -> bool:
        """Delete a comment.

        Args:
            comment_id: The comment ID

        Returns:
            True if successful

        Raises:
            ReadOnlyError: If client is in dry-run mode
            LinearAPIError: If the API request fails
        """
        if self.client.dry_run:
            raise ReadOnlyError("Cannot delete comment in dry-run mode")

        response = self.client.execute(DELETE_COMMENT_MUTATION, variables={"id": comment_id})

        data = response.get("data", {})
        if data and data.get("commentDelete"):
            result = data["commentDelete"]
            if result.get("success"):
                return True

        raise LinearAPIError("Failed to delete comment")
