"""Cycle-specific GraphQL queries."""

from linear_sdk.queries.fragments import (
    CYCLE_FRAGMENT,
    ISSUE_FRAGMENT,
    PAGE_INFO_FRAGMENT,
)

# Query to get a single cycle
CYCLE_QUERY = (
    """
query GetCycle($id: String!) {
    cycle(id: $id) {
        ...CycleFragment
    }
}
"""
    + CYCLE_FRAGMENT
)

# Query to list cycles
CYCLES_QUERY = (
    """
query ListCycles(
    $filter: CycleFilter
    $first: Int
    $after: String
    $orderBy: PaginationOrderBy
) {
    cycles(
        filter: $filter
        first: $first
        after: $after
        orderBy: $orderBy
    ) {
        nodes {
            ...CycleFragment
        }
        pageInfo {
            ...PageInfoFragment
        }
    }
}
"""
    + CYCLE_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get current cycle for a team
TEAM_CURRENT_CYCLE_QUERY = """
query GetTeamCurrentCycle($teamId: String!) {
    team(id: $teamId) {
        id
        name
        activeCycle {
            id
            number
            name
            startDate
            endDate
            progress
            scope
            completedScope
            issueCount
            completedIssueCount
        }
    }
}
"""

# Query to get cycle issues
CYCLE_ISSUES_QUERY = (
    """
query GetCycleIssues(
    $id: String!
    $first: Int
    $after: String
    $filter: IssueFilter
    $orderBy: PaginationOrderBy
) {
    cycle(id: $id) {
        id
        name
        number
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

# Query to get upcoming cycles
UPCOMING_CYCLES_QUERY = """
query GetUpcomingCycles($teamId: String!, $first: Int) {
    team(id: $teamId) {
        id
        name
        upcomingCycles(first: $first) {
            nodes {
                id
                number
                name
                startDate
                endDate
            }
        }
    }
}
"""

# Query to get cycle analytics
CYCLE_ANALYTICS_QUERY = """
query GetCycleAnalytics($id: String!) {
    cycle(id: $id) {
        id
        name
        number
        startDate
        endDate
        progress
        scope
        completedScope
        slackScope
        slackCompletedScope
        unstartedIssuesCount
        startedIssuesCount
        completedIssuesCount
        canceledIssuesCount
        issueCount
        completedIssueCount
        team {
            id
            name
            velocity
        }
    }
}
"""

# Mutation to create a cycle
CREATE_CYCLE_MUTATION = (
    """
mutation CreateCycle($input: CycleCreateInput!) {
    cycleCreate(input: $input) {
        cycle {
            ...CycleFragment
        }
        success
    }
}
"""
    + CYCLE_FRAGMENT
)

# Mutation to update a cycle
UPDATE_CYCLE_MUTATION = (
    """
mutation UpdateCycle($id: String!, $input: CycleUpdateInput!) {
    cycleUpdate(id: $id, input: $input) {
        cycle {
            ...CycleFragment
        }
        success
    }
}
"""
    + CYCLE_FRAGMENT
)

# Mutation to archive a cycle
ARCHIVE_CYCLE_MUTATION = """
mutation ArchiveCycle($id: String!) {
    cycleArchive(id: $id) {
        success
    }
}
"""

# Mutation to shift cycle
SHIFT_CYCLE_MUTATION = """
mutation ShiftCycle($id: String!, $shift: Int!) {
    cycleShiftAll(id: $id, shift: $shift) {
        success
    }
}
"""
