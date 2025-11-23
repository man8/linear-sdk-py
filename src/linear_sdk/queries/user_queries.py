"""User and team-specific GraphQL queries."""

from linear_sdk.queries.fragments import (
    ISSUE_FRAGMENT,
    PAGE_INFO_FRAGMENT,
    TEAM_FRAGMENT,
    TEAM_FULL_FRAGMENT,
    USER_FRAGMENT,
)

# Query to get the current user (viewer)
VIEWER_QUERY = (
    """
query GetViewer {
    viewer {
        ...UserFragment
    }
}
"""
    + USER_FRAGMENT
)

# Query to get viewer with teams
VIEWER_WITH_TEAMS_QUERY = (
    """
query GetViewerWithTeams {
    viewer {
        ...UserFragment
        teams {
            nodes {
                ...TeamFragment
            }
        }
    }
}
"""
    + USER_FRAGMENT
    + TEAM_FRAGMENT
)

# Query to get a single user
USER_QUERY = (
    """
query GetUser($id: String!) {
    user(id: $id) {
        ...UserFragment
    }
}
"""
    + USER_FRAGMENT
)

# Query to list users
USERS_QUERY = (
    """
query ListUsers(
    $filter: UserFilter
    $first: Int
    $after: String
    $orderBy: PaginationOrderBy
) {
    users(
        filter: $filter
        first: $first
        after: $after
        orderBy: $orderBy
    ) {
        nodes {
            ...UserFragment
        }
        pageInfo {
            ...PageInfoFragment
        }
    }
}
"""
    + USER_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get user's assigned issues
USER_ASSIGNED_ISSUES_QUERY = (
    """
query GetUserAssignedIssues(
    $id: String!
    $first: Int
    $after: String
    $filter: IssueFilter
) {
    user(id: $id) {
        id
        name
        displayName
        assignedIssues(
            first: $first
            after: $after
            filter: $filter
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

# Query to get user's created issues
USER_CREATED_ISSUES_QUERY = (
    """
query GetUserCreatedIssues(
    $id: String!
    $first: Int
    $after: String
    $filter: IssueFilter
) {
    user(id: $id) {
        id
        name
        displayName
        createdIssues(
            first: $first
            after: $after
            filter: $filter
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

# Query to get a single team
TEAM_QUERY = (
    """
query GetTeam($id: String!) {
    team(id: $id) {
        ...TeamFullFragment
    }
}
"""
    + TEAM_FULL_FRAGMENT
)

# Query to list teams
TEAMS_QUERY = (
    """
query ListTeams(
    $filter: TeamFilter
    $first: Int
    $after: String
    $orderBy: PaginationOrderBy
) {
    teams(
        filter: $filter
        first: $first
        after: $after
        orderBy: $orderBy
    ) {
        nodes {
            ...TeamFragment
        }
        pageInfo {
            ...PageInfoFragment
        }
    }
}
"""
    + TEAM_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get team members
TEAM_MEMBERS_QUERY = (
    """
query GetTeamMembers($id: String!, $first: Int, $after: String) {
    team(id: $id) {
        id
        name
        members(first: $first, after: $after) {
            nodes {
                ...UserFragment
            }
            pageInfo {
                ...PageInfoFragment
            }
        }
    }
}
"""
    + USER_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get team issues
TEAM_ISSUES_QUERY = (
    """
query GetTeamIssues(
    $id: String!
    $first: Int
    $after: String
    $filter: IssueFilter
    $orderBy: PaginationOrderBy
) {
    team(id: $id) {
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

# Query to get team states
TEAM_STATES_QUERY = """
query GetTeamStates($id: String!) {
    team(id: $id) {
        id
        name
        states {
            nodes {
                id
                name
                description
                color
                type
                position
                issueCount
            }
        }
    }
}
"""

# Query to get team labels
TEAM_LABELS_QUERY = """
query GetTeamLabels($id: String!, $first: Int, $after: String) {
    team(id: $id) {
        id
        name
        labels(first: $first, after: $after) {
            nodes {
                id
                name
                description
                color
                issueCount
                parent {
                    id
                    name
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

# Query to get team cycles
TEAM_CYCLES_QUERY = """
query GetTeamCycles(
    $id: String!
    $filter: CycleFilter
    $first: Int
    $after: String
) {
    team(id: $id) {
        id
        name
        cycles(
            filter: $filter
            first: $first
            after: $after
        ) {
            nodes {
                id
                number
                name
                startDate
                endDate
                isActive
                progress
                issueCount
                completedIssueCount
            }
            pageInfo {
                hasNextPage
                endCursor
            }
        }
    }
}
"""

# Mutation to update user settings
UPDATE_USER_MUTATION = """
mutation UpdateUser($id: String!, $input: UserUpdateInput!) {
    userUpdate(id: $id, input: $input) {
        user {
            id
            name
            displayName
            timezone
            description
            statusEmoji
            statusLabel
            statusUntilAt
        }
        success
    }
}
"""

# Mutation to update team settings
UPDATE_TEAM_MUTATION = (
    """
mutation UpdateTeam($id: String!, $input: TeamUpdateInput!) {
    teamUpdate(id: $id, input: $input) {
        team {
            ...TeamFullFragment
        }
        success
    }
}
"""
    + TEAM_FULL_FRAGMENT
)
