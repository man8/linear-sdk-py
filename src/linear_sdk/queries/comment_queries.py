"""Comment-specific GraphQL queries."""

from linear_sdk.queries.fragments import (
    PAGE_INFO_FRAGMENT,
    USER_FRAGMENT,
)

# Comment fragment
COMMENT_FRAGMENT = (
    """
fragment CommentFragment on Comment {
    id
    createdAt
    updatedAt
    archivedAt
    body
    bodyData
    editedAt
    url
    user {
        ...UserFragment
    }
    issue {
        id
        identifier
        title
    }
    parent {
        id
        body
    }
    botActor {
        id
        type
        name
        avatarUrl
    }
    reactionData
}
"""
    + USER_FRAGMENT
)

# Query to get a single comment
COMMENT_QUERY = (
    """
query GetComment($id: String!) {
    comment(id: $id) {
        ...CommentFragment
    }
}
"""
    + COMMENT_FRAGMENT
)

# Query to get issue comments
ISSUE_COMMENTS_QUERY = (
    """
query GetIssueComments(
    $issueId: String!
    $first: Int
    $after: String
    $includeArchived: Boolean
    $orderBy: PaginationOrderBy
) {
    issue(id: $issueId) {
        id
        identifier
        title
        comments(
            first: $first
            after: $after
            includeArchived: $includeArchived
            orderBy: $orderBy
        ) {
            nodes {
                ...CommentFragment
            }
            pageInfo {
                ...PageInfoFragment
            }
        }
    }
}
"""
    + COMMENT_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get comment with replies
COMMENT_WITH_REPLIES_QUERY = (
    """
query GetCommentWithReplies(
    $id: String!
    $first: Int
    $after: String
) {
    comment(id: $id) {
        ...CommentFragment
        children(first: $first, after: $after) {
            nodes {
                ...CommentFragment
            }
            pageInfo {
                ...PageInfoFragment
            }
        }
    }
}
"""
    + COMMENT_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Mutation to create a comment
CREATE_COMMENT_MUTATION = (
    """
mutation CreateComment($input: CommentCreateInput!) {
    commentCreate(input: $input) {
        comment {
            ...CommentFragment
        }
        success
    }
}
"""
    + COMMENT_FRAGMENT
)

# Mutation to update a comment
UPDATE_COMMENT_MUTATION = (
    """
mutation UpdateComment($id: String!, $input: CommentUpdateInput!) {
    commentUpdate(id: $id, input: $input) {
        comment {
            ...CommentFragment
        }
        success
    }
}
"""
    + COMMENT_FRAGMENT
)

# Mutation to delete a comment
DELETE_COMMENT_MUTATION = """
mutation DeleteComment($id: String!) {
    commentDelete(id: $id) {
        success
    }
}
"""
