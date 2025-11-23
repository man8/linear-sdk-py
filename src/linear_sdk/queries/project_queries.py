"""Project-specific GraphQL queries."""

from linear_sdk.queries.fragments import (
    ISSUE_FRAGMENT,
    LABEL_FRAGMENT,
    MILESTONE_FRAGMENT,
    PAGE_INFO_FRAGMENT,
    PROJECT_FRAGMENT,
    USER_FRAGMENT,
)

# Query to get a single project
PROJECT_QUERY = (
    """
query GetProject($id: String!) {
    project(id: $id) {
        ...ProjectFragment
    }
}
"""
    + PROJECT_FRAGMENT
)

# Query to list projects
PROJECTS_QUERY = (
    """
query ListProjects(
    $filter: ProjectFilter
    $first: Int
    $after: String
    $orderBy: PaginationOrderBy
) {
    projects(
        filter: $filter
        first: $first
        after: $after
        orderBy: $orderBy
    ) {
        nodes {
            ...ProjectFragment
        }
        pageInfo {
            ...PageInfoFragment
        }
    }
}
"""
    + PROJECT_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get project with milestones
PROJECT_WITH_MILESTONES_QUERY = (
    """
query GetProjectWithMilestones($id: String!) {
    project(id: $id) {
        ...ProjectFragment
        milestones {
            nodes {
                ...MilestoneFragment
            }
        }
    }
}
"""
    + PROJECT_FRAGMENT
    + MILESTONE_FRAGMENT
)

# Query to get project issues
PROJECT_ISSUES_QUERY = (
    """
query GetProjectIssues(
    $id: String!
    $first: Int
    $after: String
    $filter: IssueFilter
    $orderBy: PaginationOrderBy
) {
    project(id: $id) {
        id
        name
        issues(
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
}
"""
    + ISSUE_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get project members and labels
PROJECT_DETAILS_QUERY = (
    """
query GetProjectDetails($id: String!) {
    project(id: $id) {
        ...ProjectFragment
        members {
            nodes {
                ...UserFragment
            }
        }
        labels {
            nodes {
                ...LabelFragment
            }
        }
    }
}
"""
    + PROJECT_FRAGMENT
    + USER_FRAGMENT
    + LABEL_FRAGMENT
)

# Query to get project updates
PROJECT_UPDATES_QUERY = """
query GetProjectUpdates($id: String!, $first: Int, $after: String) {
    project(id: $id) {
        id
        name
        projectUpdates(first: $first, after: $after) {
            nodes {
                id
                body
                url
                createdAt
                user {
                    id
                    name
                    displayName
                    avatarUrl
                }
            }
            pageInfo {
                hasNextPage
                endCursor
            }
        }
    }
}
"""

# Mutation to create a project
CREATE_PROJECT_MUTATION = (
    """
mutation CreateProject($input: ProjectCreateInput!) {
    projectCreate(input: $input) {
        project {
            ...ProjectFragment
        }
        success
    }
}
"""
    + PROJECT_FRAGMENT
)

# Mutation to update a project
UPDATE_PROJECT_MUTATION = (
    """
mutation UpdateProject($id: String!, $input: ProjectUpdateInput!) {
    projectUpdate(id: $id, input: $input) {
        project {
            ...ProjectFragment
        }
        success
    }
}
"""
    + PROJECT_FRAGMENT
)

# Mutation to archive a project
ARCHIVE_PROJECT_MUTATION = """
mutation ArchiveProject($id: String!) {
    projectArchive(id: $id) {
        success
    }
}
"""

# Mutation to unarchive a project
UNARCHIVE_PROJECT_MUTATION = """
mutation UnarchiveProject($id: String!) {
    projectUnarchive(id: $id) {
        success
    }
}
"""

# Mutation to delete a project
DELETE_PROJECT_MUTATION = """
mutation DeleteProject($id: String!) {
    projectDelete(id: $id) {
        success
    }
}
"""

# Mutation to add a project update
ADD_PROJECT_UPDATE_MUTATION = """
mutation AddProjectUpdate($projectId: String!, $body: String!) {
    projectUpdateCreate(
        input: {
            projectId: $projectId
            body: $body
        }
    ) {
        projectUpdate {
            id
            body
            url
            createdAt
            user {
                id
                name
                displayName
            }
        }
        success
    }
}
"""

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
