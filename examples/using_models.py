"""Example of working with PyLinear Pydantic models."""

from datetime import date

from linear_sdk.models.cycle import Cycle
from linear_sdk.models.issue import Issue, IssueCreateInput, IssueUpdateInput
from linear_sdk.models.project import Project

# Example: Creating an Issue from API response data
issue_data = {
    "id": "issue_123",
    "identifier": "EX-1234",
    "title": "Fix payment processing bug",
    "description": "Payments fail when user has multiple cards",
    "url": "https://linear.app/team/issue/EX-1234",
    "branchName": "ex-1234-fix-payment-processing-bug",
    "priority": 2,  # High priority
    "priorityLabel": "High",
    "createdAt": "2024-01-15T10:00:00.000Z",
    "updatedAt": "2024-01-15T14:30:00.000Z",
    "dueDate": "2024-01-20",
    "sortOrder": 1234.5,
    "subIssueCount": 0,
    "commentCount": 3,
    "attachmentCount": 1,
    "customerTicketCount": 2,
    "state": {
        "id": "state_123",
        "name": "In Progress",
        "type": "started",
        "color": "#f2c94c",
        "position": 2.0,
        "createdAt": "2023-01-01T00:00:00.000Z",
        "updatedAt": "2023-01-01T00:00:00.000Z",
    },
    "team": {
        "id": "team_123",
        "key": "EX",
        "name": "Example Team",
        "createdAt": "2023-01-01T00:00:00.000Z",
        "updatedAt": "2023-01-01T00:00:00.000Z",
    },
    "creator": {
        "id": "user_123",
        "email": "alice@example.com",
        "name": "Alice Developer",
        "displayName": "Alice",
        "active": True,
        "admin": False,
        "guest": False,
        "createdAt": "2023-01-01T00:00:00.000Z",
        "updatedAt": "2023-01-01T00:00:00.000Z",
    },
    "assignee": {
        "id": "user_456",
        "email": "bob@example.com",
        "name": "Bob Engineer",
        "displayName": "Bob",
        "active": True,
        "admin": False,
        "guest": False,
        "createdAt": "2023-01-01T00:00:00.000Z",
        "updatedAt": "2023-01-01T00:00:00.000Z",
    },
    "labels": [],
}

# Create Issue model from data
issue = Issue(**issue_data)

# Access fields with type safety
print(f"Issue: {issue.identifier} - {issue.title}")
print(f"Priority: {issue.priority_label} ({issue.priority})")
print(f"State: {issue.state.name} ({issue.state.type})")
print(f"Assignee: {issue.assignee.display_name if issue.assignee else 'Unassigned'}")
print(f"Due date: {issue.due_date}")

# Example: Creating input for a new issue
create_input = IssueCreateInput(
    title="Implement dark mode",
    description="Add dark mode support to the application",
    teamId="team_123",
    priority=3,  # Normal priority
    estimate=5.0,
    dueDate=date(2024, 2, 1),
    projectId="proj_789",
    labelIds=["label_1", "label_2"],
)

# Convert to dict for GraphQL mutation
create_data = create_input.model_dump(by_alias=True, exclude_none=True)
print("\nCreate input data:")
print(create_data)

# Example: Update input
update_input = IssueUpdateInput(
    title="Implement dark mode [UPDATED]",
    priority=2,  # Increased priority
    assigneeId="user_789",
    stateId="state_456",
)

update_data = update_input.model_dump(by_alias=True, exclude_none=True)
print("\nUpdate input data:")
print(update_data)

# Example: Working with Projects
project_data = {
    "id": "proj_123",
    "name": "Q1 2024 Features",
    "description": "New features for Q1 2024",
    "url": "https://linear.app/team/project/q1-2024-features",
    "state": "started",
    "startDate": "2024-01-01",
    "targetDate": "2024-03-31",
    "progress": 25.0,
    "scope": 100.0,
    "completedScope": 25.0,
    "issueCount": 20,
    "completedIssueCount": 5,
    "createdAt": "2024-01-01T00:00:00.000Z",
    "updatedAt": "2024-01-15T00:00:00.000Z",
    "team": {
        "id": "team_123",
        "key": "EX",
        "name": "Example Team",
        "createdAt": "2023-01-01T00:00:00.000Z",
        "updatedAt": "2023-01-01T00:00:00.000Z",
    },
}

project = Project(**project_data)
print(f"\nProject: {project.name}")
print(f"Progress: {project.progress}% ({project.completed_scope}/{project.scope} points)")
print(f"Timeline: {project.start_date} to {project.target_date}")

# Example: Validation
try:
    # This will fail validation - priority must be 0-4
    invalid_issue = Issue(
        **{
            **issue_data,
            "priority": 5,  # Invalid!
        },
    )
except ValueError as e:
    print(f"\nValidation error: {e}")

# Example: Working with cycles
cycle_data = {
    "id": "cycle_123",
    "number": 42,
    "name": "Sprint 42",
    "startDate": "2024-01-15",
    "endDate": "2024-01-29",
    "progress": 45.0,
    "scope": 50.0,
    "completedScope": 22.5,
    "isActive": True,
    "isPast": False,
    "isFuture": False,
    "isNext": False,
    "isPrevious": False,
    "issueCount": 10,
    "completedIssueCount": 4,
    "createdAt": "2024-01-15T00:00:00.000Z",
    "updatedAt": "2024-01-20T00:00:00.000Z",
    "team": {
        "id": "team_123",
        "key": "EX",
        "name": "Example Team",
        "createdAt": "2023-01-01T00:00:00.000Z",
        "updatedAt": "2023-01-01T00:00:00.000Z",
    },
}

cycle = Cycle(**cycle_data)
print(f"\nActive Cycle: {cycle.name}")
print(f"Duration: {cycle.start_date} to {cycle.end_date}")
print(f"Progress: {cycle.completed_issue_count}/{cycle.issue_count} issues completed")
