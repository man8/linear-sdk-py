"""Label-specific GraphQL queries."""

from linear_sdk.queries.fragments import (
    LABEL_FRAGMENT,
    PAGE_INFO_FRAGMENT,
)

# Query to get a single label
LABEL_QUERY = (
    """
query GetLabel($id: String!) {
    issueLabel(id: $id) {
        ...LabelFragment
    }
}
"""
    + LABEL_FRAGMENT
)

# Query to list all labels
LABELS_QUERY = (
    """
query ListLabels(
    $filter: IssueLabelFilter
    $first: Int
    $after: String
    $orderBy: PaginationOrderBy
) {
    issueLabels(
        filter: $filter
        first: $first
        after: $after
        orderBy: $orderBy
    ) {
        nodes {
            ...LabelFragment
        }
        pageInfo {
            ...PageInfoFragment
        }
    }
}
"""
    + LABEL_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get label hierarchy
LABEL_HIERARCHY_QUERY = """
query GetLabelHierarchy($id: String!) {
    issueLabel(id: $id) {
        id
        name
        description
        color
        issueCount
        parent {
            id
            name
            color
        }
        children {
            nodes {
                id
                name
                description
                color
                issueCount
            }
        }
    }
}
"""

# Query to search labels
SEARCH_LABELS_QUERY = """
query SearchLabels($term: String!, $teamId: String) {
    issueLabels(
        filter: {
            name: { contains: $term }
            team: { id: { eq: $teamId } }
        }
        first: 20
    ) {
        nodes {
            id
            name
            description
            color
            issueCount
            team {
                id
                name
            }
        }
    }
}
"""

# Mutation to create a label
CREATE_LABEL_MUTATION = (
    """
mutation CreateLabel($input: IssueLabelCreateInput!) {
    issueLabelCreate(input: $input) {
        issueLabel {
            ...LabelFragment
        }
        success
    }
}
"""
    + LABEL_FRAGMENT
)

# Mutation to update a label
UPDATE_LABEL_MUTATION = (
    """
mutation UpdateLabel($id: String!, $input: IssueLabelUpdateInput!) {
    issueLabelUpdate(id: $id, input: $input) {
        issueLabel {
            ...LabelFragment
        }
        success
    }
}
"""
    + LABEL_FRAGMENT
)

# Mutation to delete a label
DELETE_LABEL_MUTATION = """
mutation DeleteLabel($id: String!) {
    issueLabelDelete(id: $id) {
        success
    }
}
"""
