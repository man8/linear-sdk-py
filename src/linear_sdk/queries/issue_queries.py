"""Issue-specific GraphQL queries."""

from linear_sdk.queries.fragments import (
    ATTACHMENT_FRAGMENT,
    COMMENT_FRAGMENT,
    ISSUE_FRAGMENT,
    ISSUE_WITH_RELATIONS_FRAGMENT,
    PAGE_INFO_FRAGMENT,
)

# Query to get a single issue
ISSUE_QUERY = (
    """
query GetIssue($id: String!) {
    issue(id: $id) {
        ...IssueFragment
    }
}
"""
    + ISSUE_FRAGMENT
)

# Query to get a single issue with all relationships
ISSUE_WITH_RELATIONS_QUERY = (
    """
query GetIssueWithRelations($id: String!) {
    issue(id: $id) {
        ...IssueWithRelationsFragment
    }
}
"""
    + ISSUE_WITH_RELATIONS_FRAGMENT
)

# Query to list issues
ISSUES_QUERY = (
    """
query ListIssues(
    $filter: IssueFilter
    $first: Int
    $after: String
    $orderBy: PaginationOrderBy
) {
    issues(
        filter: $filter
        first: $first
        after: $after
        orderBy: $orderBy
    ) {
        nodes {
            ...IssueFragment
        }
        pageInfo {
            ...PageInfoFragment
        }
    }
}
"""
    + ISSUE_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to search issues
SEARCH_ISSUES_QUERY = (
    """
query SearchIssues(
    $term: String!
    $first: Int
    $after: String
    $filter: IssueFilter
    $orderBy: PaginationOrderBy
) {
    searchIssues(
        term: $term
        first: $first
        after: $after
        filter: $filter
        orderBy: $orderBy
    ) {
        nodes {
            ...IssueFragment
        }
        pageInfo {
            ...PageInfoFragment
        }
    }
}
"""
    + ISSUE_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get issue comments
ISSUE_COMMENTS_QUERY = (
    """
query GetIssueComments($id: String!, $first: Int, $after: String) {
    issue(id: $id) {
        comments(first: $first, after: $after) {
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

# Query to get issue attachments
ISSUE_ATTACHMENTS_QUERY = (
    """
query GetIssueAttachments($id: String!, $first: Int, $after: String) {
    issue(id: $id) {
        attachments(first: $first, after: $after) {
            nodes {
                ...AttachmentFragment
            }
            pageInfo {
                ...PageInfoFragment
            }
        }
    }
}
"""
    + ATTACHMENT_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get issue children
ISSUE_CHILDREN_QUERY = (
    """
query GetIssueChildren($id: String!, $first: Int, $after: String) {
    issue(id: $id) {
        children(first: $first, after: $after) {
            nodes {
                ...IssueFragment
            }
            pageInfo {
                ...PageInfoFragment
            }
        }
    }
}
"""
    + ISSUE_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get related issues (blocks/blocked by)
ISSUE_RELATIONS_QUERY = """
query GetIssueRelations($id: String!) {
    issue(id: $id) {
        id
        identifier
        title
        relations {
            nodes {
                id
                type
                issue {
                    id
                    identifier
                    title
                    state {
                        name
                        type
                    }
                }
                relatedIssue {
                    id
                    identifier
                    title
                    state {
                        name
                        type
                    }
                }
            }
        }
        inverseRelations {
            nodes {
                id
                type
                issue {
                    id
                    identifier
                    title
                    state {
                        name
                        type
                    }
                }
                relatedIssue {
                    id
                    identifier
                    title
                    state {
                        name
                        type
                    }
                }
            }
        }
    }
}
"""

# Mutation to create an issue
CREATE_ISSUE_MUTATION = (
    """
mutation CreateIssue($input: IssueCreateInput!) {
    issueCreate(input: $input) {
        issue {
            ...IssueFragment
        }
        success
    }
}
"""
    + ISSUE_FRAGMENT
)

# Mutation to update an issue
UPDATE_ISSUE_MUTATION = (
    """
mutation UpdateIssue($id: String!, $input: IssueUpdateInput!) {
    issueUpdate(id: $id, input: $input) {
        issue {
            ...IssueFragment
        }
        success
    }
}
"""
    + ISSUE_FRAGMENT
)

# Mutation to archive an issue
ARCHIVE_ISSUE_MUTATION = """
mutation ArchiveIssue($id: String!) {
    issueArchive(id: $id) {
        success
    }
}
"""

# Mutation to unarchive an issue
UNARCHIVE_ISSUE_MUTATION = """
mutation UnarchiveIssue($id: String!) {
    issueUnarchive(id: $id) {
        success
    }
}
"""

# Mutation to delete an issue
DELETE_ISSUE_MUTATION = """
mutation DeleteIssue($id: String!) {
    issueDelete(id: $id) {
        success
    }
}
"""

# Mutation to add a comment
ADD_COMMENT_MUTATION = (
    """
mutation AddComment($issueId: String!, $body: String!, $parentId: String) {
    commentCreate(
        input: {
            issueId: $issueId
            body: $body
            parentId: $parentId
        }
    ) {
        comment {
            ...CommentFragment
        }
        success
    }
}
"""
    + COMMENT_FRAGMENT
)

# Mutation to update labels
UPDATE_ISSUE_LABELS_MUTATION = """
mutation UpdateIssueLabels($id: String!, $labelIds: [String!]!) {
    issueUpdate(id: $id, input: { labelIds: $labelIds }) {
        issue {
            id
            labels {
                nodes {
                    id
                    name
                    color
                }
            }
        }
        success
    }
}
"""

# Mutation to create issue relation
CREATE_ISSUE_RELATION_MUTATION = """
mutation CreateIssueRelation(
  $issueId: String!,
  $relatedIssueId: String!,
  $type: IssueRelationType!
) {
    issueRelationCreate(
        input: {
            issueId: $issueId
            relatedIssueId: $relatedIssueId
            type: $type
        }
    ) {
        issueRelation {
            id
            type
        }
        success
    }
}
"""

# Mutation to remove issue relation
REMOVE_ISSUE_RELATION_MUTATION = """
mutation RemoveIssueRelation($id: String!) {
    issueRelationDelete(id: $id) {
        success
    }
}
"""
