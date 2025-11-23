"""Example of using PyLinear GraphQL queries and builders."""

from linear_sdk.queries import (
    ISSUE_QUERY,
    ISSUES_QUERY,
    IssueFilterBuilder,
    ProjectFilterBuilder,
    QueryBuilder,
    build_issue_query,
)

# Example 1: Using pre-built queries
# The queries include all necessary fragments
print("=== Pre-built Issue Query ===")
print(ISSUE_QUERY[:200] + "...")  # Show first 200 chars

# Example 2: Using filter builders
print("\n=== Building Complex Filters ===")

# Build a complex issue filter
issue_filter = (
    IssueFilterBuilder()
    .team("team_123")
    .state_type("started")  # In progress issues
    .priority_gte(2)  # High or urgent priority
    .has_due_date(True)
    .due_date_before("2024-02-01")
    .labels(["bug", "critical"])  # Must have both labels
    .started(True)
    .build()
)

print("Issue filter:")
print(issue_filter)

# Build a project filter
project_filter = (
    ProjectFilterBuilder()
    .team("team_123")
    .states(["planned", "started"])
    .search_query("payment")
    .build()
)

print("\nProject filter:")
print(project_filter)

# Example 3: Using the query builder for custom queries
print("\n=== Custom Query Building ===")

# Build a custom issue query with specific fields
custom_query = QueryBuilder()
custom_query.add_fields("id", "identifier", "title", "priority", "dueDate")
custom_query.add_object("assignee", ["id", "name", "email"])
custom_query.add_object(
    "state",
    ["id", "name", "type", "color"],
)
custom_query.add_connection(
    "labels",
    ["id", "name", "color"],
    include_page_info=False,
)
custom_query.add_connection(
    "comments",
    ["id", "body", "createdAt", "user { name }"],
    args={"first": 5},
)

print("Custom query selection:")
print(custom_query.build())

# Example 4: Using the helper function
print("\n=== Helper Function ===")

# Build an issue query with relations
issue_fields = build_issue_query(
    fields=["description", "priority", "estimate", "dueDate"],
    include_relations=True,
    include_comments=True,
    include_attachments=False,
)

print("Generated issue fields:")
print(issue_fields)

# Example 5: Combining everything in a GraphQL request
print("\n=== Complete GraphQL Request ===")

# This is what you'd send to the Linear API
graphql_variables = {
    "filter": issue_filter,
    "first": 20,
    "after": None,
}

# The query uses our pre-built ISSUES_QUERY
print("Query:", ISSUES_QUERY.split("\n")[0])  # First line
print("Variables:", graphql_variables)

# Example 6: Mutation with input
print("\n=== Mutation Example ===")

create_issue_input = {
    "title": "Fix payment processing bug",
    "description": "Payments fail when user has multiple cards",
    "teamId": "team_123",
    "priority": 2,
    "estimate": 5,
    "assigneeId": "user_456",
    "labelIds": ["label_bug", "label_urgent"],
    "projectId": "proj_789",
}

print("Create issue mutation variables:")
print({"input": create_issue_input})

# Example 7: Building a custom connection query
print("\n=== Custom Connection Query ===")

# Build a query for paginated team members
team_members_query = QueryBuilder()
team_members_query.add_fields("id", "name", "key")
team_members_query.add_connection(
    "members",
    [
        "id",
        "name",
        "displayName",
        "email",
        "active",
        "assignedIssueCount",
    ],
    include_page_info=True,
    args={"first": "$first", "after": "$after"},  # Use variables
)

print("Team members query:")
print(f"team(id: $teamId) {{\n  {team_members_query.build()}\n}}")

# Example 8: Filter for finding stale issues
print("\n=== Stale Issues Filter ===")

stale_filter = (
    IssueFilterBuilder()
    .state_type("started")
    .updated_after("-P30D")  # Not updated in 30 days
    .has_due_date(False)  # No due date set
    .build()
)

print("Stale issues filter:")
print(stale_filter)
