"""GraphQL fragments for reusable query parts.

These fragments are designed to match our Pydantic models and can be
composed together for efficient queries.
"""

# User fragment
USER_FRAGMENT = """
fragment UserFragment on User {
    id
    email
    name
    displayName
    avatarUrl
    active
    admin
    guest
    isMe
    timezone
    description
    statusEmoji
    statusLabel
    statusUntilAt
    disableReason
    inviteHash
    createdIssueCount
    createdAt
    updatedAt
}
"""

# Team fragment (minimal version for nested queries)
TEAM_FRAGMENT = """
fragment TeamFragment on Team {
    id
    key
    name
    description
    icon
    color
    private
    timezone
    issueCount
    createdAt
    updatedAt
}
"""

# Full team fragment with all settings
TEAM_FULL_FRAGMENT = """
fragment TeamFullFragment on Team {
    id
    key
    name
    description
    icon
    color
    private
    timezone
    cycleEnabled
    cycleStartDay
    cycleDuration
    cycleCooldownTime
    cycleIssueAutoAssignStarted
    cycleIssueAutoAssignCompleted
    cycleLockToActive
    issueEstimationType
    issueEstimationExtended
    issueEstimationAllowZero
    issueOrderingNoPriorityFirst
    defaultIssueEstimate
    triageEnabled
    defaultTemplateForMembers
    defaultTemplateForNonMembers
    gitBranchFormat
    gitLinkbackMessagesEnabled
    gitPublicLinkbackMessagesEnabled
    issueCount
    createdAt
    updatedAt
    activeCycle {
        id
        number
        name
    }
}
"""

# Label fragment
LABEL_FRAGMENT = """
fragment LabelFragment on IssueLabel {
    id
    name
    description
    color
    createdAt
    updatedAt
    parent {
        id
        name
        color
    }
}
"""

# Comment fragment
COMMENT_FRAGMENT = (
    """
fragment CommentFragment on Comment {
    id
    body
    url
    createdAt
    updatedAt
    user {
        ...UserFragment
    }
    parent {
        id
    }
}
"""
    + USER_FRAGMENT
)

# Attachment fragment
ATTACHMENT_FRAGMENT = (
    """
fragment AttachmentFragment on Attachment {
    id
    url
    title
    subtitle
    metadata
    createdAt
    updatedAt
    creator {
        ...UserFragment
    }
}
"""
    + USER_FRAGMENT
)

# Page info fragment for pagination
PAGE_INFO_FRAGMENT = """
fragment PageInfoFragment on PageInfo {
    hasNextPage
    hasPreviousPage
    startCursor
    endCursor
}
"""

# Workflow state fragment
WORKFLOW_STATE_FRAGMENT = """
fragment WorkflowStateFragment on WorkflowState {
    id
    name
    description
    color
    type
    position
    createdAt
    updatedAt
}
"""

# Milestone fragment
MILESTONE_FRAGMENT = """
fragment MilestoneFragment on Milestone {
    id
    name
    description
    targetDate
    progress
    scope
    completedScope
    issueCount
    completedIssueCount
    createdAt
    updatedAt
}
"""

# Project fragment
PROJECT_FRAGMENT = (
    """
fragment ProjectFragment on Project {
    id
    name
    description
    url
    state
    startDate
    targetDate
    completedAt
    canceledAt
    startedAt
    progress
    scope
    completedScope
    slackStartedScope
    slackCompletedScope
    issueCount
    completedIssueCount
    autoArchiveIn
    sortOrder
    lastStatusUpdateAt
    createdAt
    updatedAt
    lead {
        ...UserFragment
    }
    team {
        ...TeamFragment
    }
}
"""
    + USER_FRAGMENT
    + TEAM_FRAGMENT
)

# Cycle fragment
CYCLE_FRAGMENT = (
    """
fragment CycleFragment on Cycle {
    id
    number
    name
    description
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
    isActive
    isPast
    isFuture
    isNext
    isPrevious
    issueCount
    completedIssueCount
    completedAt
    createdAt
    updatedAt
    team {
        ...TeamFragment
    }
}
"""
    + TEAM_FRAGMENT
)

# Issue fragment
ISSUE_FRAGMENT = (
    """
fragment IssueFragment on Issue {
    id
    identifier
    title
    description
    url
    branchName
    priority
    priorityLabel
    estimate
    startedAt
    completedAt
    canceledAt
    dueDate
    slaStartedAt
    slaBreachesAt
    trashed
    triagedAt
    sortOrder
    previousIdentifiers
    customerTicketCount
    createdAt
    updatedAt
    assignee {
        ...UserFragment
    }
    creator {
        ...UserFragment
    }
    state {
        ...WorkflowStateFragment
    }
    team {
        ...TeamFragment
    }
    labels {
        nodes {
            ...LabelFragment
        }
    }
}
"""
    + USER_FRAGMENT
    + WORKFLOW_STATE_FRAGMENT
    + TEAM_FRAGMENT
    + LABEL_FRAGMENT
)

# Extended issue fragment with relationships
ISSUE_WITH_RELATIONS_FRAGMENT = (
    ISSUE_FRAGMENT[:-4]  # Remove closing triple quotes
    + """
    project {
        ...ProjectFragment
    }
    milestone {
        ...MilestoneFragment
    }
    cycle {
        ...CycleFragment
    }
    parent {
        id
        identifier
        title
    }
    subscribers {
        nodes {
            ...UserFragment
        }
    }
}
"""
    + USER_FRAGMENT
    + WORKFLOW_STATE_FRAGMENT
    + TEAM_FRAGMENT
    + LABEL_FRAGMENT
    + PROJECT_FRAGMENT
    + MILESTONE_FRAGMENT
    + CYCLE_FRAGMENT
)
