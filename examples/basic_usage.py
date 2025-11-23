"""Basic usage example for PyLinear."""

import os

from linear_sdk import LinearClient
from linear_sdk.exceptions import NotFoundError, ReadOnlyError

# Initialize client in read-only mode (default) using env token
client = LinearClient(token=os.getenv("LINEAR_API_KEY", "lin_api_example"))

# Get an issue
try:
    issue = client.get_issue("EX-1234")
    print(f"Issue: {issue.title}")
    print(f"Status: {issue.state.name}")
    print(f"Assignee: {issue.assignee.name if issue.assignee else 'Unassigned'}")
except NotFoundError:
    print("Issue not found")

# List issues with filters
issues = client.get_issues(team_id="team_123", state=["In Progress", "Todo"], limit=10)

for issue in issues:
    print(f"- {issue.identifier}: {issue.title}")

# Try to create an issue (will fail in read-only mode)
try:
    new_issue = client.create_issue(
        title="New feature request", description="Add dark mode support", team_id="team_123",
    )
except ReadOnlyError:
    print("Cannot create issues in read-only mode")

# Create a read-write client if you need to make changes
rw_client = LinearClient(token=os.getenv("LINEAR_API_KEY", "lin_api_example"), read_only=False)

# Now you can create issues
new_issue = rw_client.create_issue(
    title="New feature request",
    description="Add dark mode support",
    team_id="team_123",
    labels=["enhancement", "ui"],
    priority=2,  # High priority
)

print(f"Created issue: {new_issue.identifier}")

# Update an issue
updated = rw_client.update_issue("EX-1234", state="In Progress", assignee_id="user_456")

# Search for issues
results = client.search_issues(query="dark mode", team_id="team_123")

# Iterate over all issues (handles pagination automatically)
for issue in client.iter_issues(team_id="team_123"):
    if issue.priority == 1:  # Urgent
        print(f"URGENT: {issue.identifier} - {issue.title}")

# Get project information
project = client.get_project("backend-refactor")
print(f"Project progress: {project.progress}%")

# Get team cycles
cycles = client.get_team_cycles("team_123", type="current")
if cycles:
    current_cycle = cycles[0]
    print(f"Current cycle: {current_cycle.name}")
    print(f"Progress: {current_cycle.progress}%")

# Execute custom GraphQL query
query = """
    query GetIssueComments($id: String!) {
        issue(id: $id) {
            comments {
                nodes {
                    body
                    user {
                        name
                    }
                    createdAt
                }
            }
        }
    }
"""

result = client.execute_query(query, variables={"id": "issue_123"})
comments = result["data"]["issue"]["comments"]["nodes"]

for comment in comments:
    print(f"{comment['user']['name']}: {comment['body']}")
