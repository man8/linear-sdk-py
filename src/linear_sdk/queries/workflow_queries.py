"""Workflow state-specific GraphQL queries."""

from linear_sdk.queries.fragments import (
    PAGE_INFO_FRAGMENT,
    WORKFLOW_STATE_FRAGMENT,
)

# Query to get a single workflow state
WORKFLOW_STATE_QUERY = (
    """
query GetWorkflowState($id: String!) {
    workflowState(id: $id) {
        ...WorkflowStateFragment
    }
}
"""
    + WORKFLOW_STATE_FRAGMENT
)

# Query to list all workflow states
WORKFLOW_STATES_QUERY = (
    """
query ListWorkflowStates(
    $filter: WorkflowStateFilter
    $first: Int
    $after: String
    $orderBy: PaginationOrderBy
) {
    workflowStates(
        filter: $filter
        first: $first
        after: $after
        orderBy: $orderBy
    ) {
        nodes {
            ...WorkflowStateFragment
        }
        pageInfo {
            ...PageInfoFragment
        }
    }
}
"""
    + WORKFLOW_STATE_FRAGMENT
    + PAGE_INFO_FRAGMENT
)

# Query to get team workflow
TEAM_WORKFLOW_QUERY = """
query GetTeamWorkflow($teamId: String!) {
    team(id: $teamId) {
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

# Query to get workflow state transitions
WORKFLOW_TRANSITIONS_QUERY = """
query GetWorkflowTransitions($teamId: String!) {
    team(id: $teamId) {
        id
        name
        workflowStates {
            nodes {
                id
                name
                type
                position
                transitions {
                    nodes {
                        id
                        fromState {
                            id
                            name
                        }
                        toState {
                            id
                            name
                        }
                    }
                }
            }
        }
    }
}
"""

# Mutation to create a workflow state
CREATE_WORKFLOW_STATE_MUTATION = (
    """
mutation CreateWorkflowState($input: WorkflowStateCreateInput!) {
    workflowStateCreate(input: $input) {
        workflowState {
            ...WorkflowStateFragment
        }
        success
    }
}
"""
    + WORKFLOW_STATE_FRAGMENT
)

# Mutation to update a workflow state
UPDATE_WORKFLOW_STATE_MUTATION = (
    """
mutation UpdateWorkflowState($id: String!, $input: WorkflowStateUpdateInput!) {
    workflowStateUpdate(id: $id, input: $input) {
        workflowState {
            ...WorkflowStateFragment
        }
        success
    }
}
"""
    + WORKFLOW_STATE_FRAGMENT
)

# Mutation to archive a workflow state
ARCHIVE_WORKFLOW_STATE_MUTATION = """
mutation ArchiveWorkflowState($id: String!) {
    workflowStateArchive(id: $id) {
        success
    }
}
"""
