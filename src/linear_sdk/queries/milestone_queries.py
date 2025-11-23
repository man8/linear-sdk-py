"""Milestone-specific GraphQL queries."""

from linear_sdk.queries.fragments import (
    ISSUE_FRAGMENT,
    PAGE_INFO_FRAGMENT,
)

# Milestone fragment
MILESTONE_FRAGMENT = """
fragment MilestoneFragment on Milestone {
    id
    createdAt
    updatedAt
    archivedAt
    name
    description
    sortOrder
    targetDate
    progress
    scopeProgress
    issueCount
    completedIssueCount
    scopedIssueCount
    completedScopedIssueCount
    project {
        id
        name
        identifier
    }
}
"""

# Query to get a single milestone
MILESTONE_QUERY = (
    """
query GetMilestone($id: String!) {
    milestone(id: $id) {
        ...MilestoneFragment
    }
}
"""
    + MILESTONE_FRAGMENT
)

# Query to get milestone with issues
MILESTONE_WITH_ISSUES_QUERY = (
    """
query GetMilestoneWithIssues(
    $id: String!
    $issuesFirst: Int
    $issuesAfter: String
) {
    milestone(id: $id) {
        ...MilestoneFragment
        issues(first: $issuesFirst, after: $issuesAfter) {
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
    + MILESTONE_FRAGMENT
    + ISSUE_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to list project milestones
PROJECT_MILESTONES_QUERY = (
    """
query GetProjectMilestones(
    $projectId: String!
    $first: Int
    $after: String
    $includeArchived: Boolean
) {
    project(id: $projectId) {
        id
        name
        milestones(
            first: $first
            after: $after
            includeArchived: $includeArchived
        ) {
            nodes {
                ...MilestoneFragment
            }
            pageInfo {
                ...PageInfoFragment
            }
        }
    }
}
"""
    + MILESTONE_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Mutation to create a milestone
CREATE_MILESTONE_MUTATION = (
    """
mutation CreateMilestone($input: MilestoneCreateInput!) {
    milestoneCreate(input: $input) {
        milestone {
            ...MilestoneFragment
        }
        success
    }
}
"""
    + MILESTONE_FRAGMENT
)

# Mutation to update a milestone
UPDATE_MILESTONE_MUTATION = (
    """
mutation UpdateMilestone($id: String!, $input: MilestoneUpdateInput!) {
    milestoneUpdate(id: $id, input: $input) {
        milestone {
            ...MilestoneFragment
        }
        success
    }
}
"""
    + MILESTONE_FRAGMENT
)

# Mutation to delete a milestone
DELETE_MILESTONE_MUTATION = """
mutation DeleteMilestone($id: String!) {
    milestoneDelete(id: $id) {
        success
    }
}
"""
