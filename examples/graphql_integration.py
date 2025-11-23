"""Example of integrating PyLinear queries with the gql library.

This shows how the queries will be used in the actual LinearClient implementation.
"""

from typing import Optional

from gql import Client, gql
from gql.transport.requests import RequestsHTTPTransport

from linear_sdk.exceptions import LinearAPIError
from linear_sdk.models.issue import Issue, IssueCreateInput
from linear_sdk.queries import (
    CREATE_ISSUE_MUTATION,
    ISSUE_QUERY,
    ISSUES_QUERY,
    IssueFilterBuilder,
)

# Note: This is example code showing the integration pattern
# The actual implementation will be in the LinearClient class

# Example 1: Setting up the GraphQL client
transport = RequestsHTTPTransport(
    url="https://api.linear.app/graphql",
    headers={
        "Authorization": "Bearer YOUR_LINEAR_API_KEY",
        "Content-Type": "application/json",
    },
)

client = Client(transport=transport, fetch_schema_from_transport=True)


# Example 2: Executing a simple query
def get_issue(issue_id: str) -> Issue:
    """Get a single issue by ID."""
    # Parse the query string into a GraphQL document
    query = gql(ISSUE_QUERY)

    # Execute the query
    result = client.execute(query, variable_values={"id": issue_id})

    # Parse the result into our Pydantic model
    issue_data = result["issue"]
    return Issue(**issue_data)


# Example 3: Executing a query with filters
def list_team_issues(team_id: str, priority: int) -> list[Issue]:
    """List issues for a team with minimum priority."""
    # Build the filter
    filter_obj = IssueFilterBuilder().team(team_id).priority_gte(priority).build()

    # Parse and execute the query
    query = gql(ISSUES_QUERY)
    variables = {
        "filter": filter_obj,
        "first": 50,
    }

    result = client.execute(query, variable_values=variables)

    # Parse results into Pydantic models
    issues_data = result["issues"]["nodes"]
    return [Issue(**data) for data in issues_data]


# Example 4: Executing a mutation
def create_issue(title: str, team_id: str, description: str = "") -> Issue:
    """Create a new issue."""
    # Create input using Pydantic model
    input_data = IssueCreateInput(
        title=title,
        teamId=team_id,
        description=description,
    )

    # Convert to dict for GraphQL
    mutation = gql(CREATE_ISSUE_MUTATION)
    variables = {"input": input_data.model_dump(by_alias=True, exclude_none=True)}

    result = client.execute(mutation, variable_values=variables)

    # Check success
    if not result["issueCreate"]["success"]:
        raise LinearAPIError("create_issue_failed")

    # Return the created issue
    issue_data = result["issueCreate"]["issue"]
    return Issue(**issue_data)


# Example 5: Handling pagination
def get_all_issues(team_id: str) -> list[Issue]:
    """Get all issues for a team, handling pagination."""
    all_issues = []
    has_next = True
    cursor = None

    query = gql(ISSUES_QUERY)

    while has_next:
        variables = {
            "filter": {"team": {"id": {"eq": team_id}}},
            "first": 100,
            "after": cursor,
        }

        result = client.execute(query, variable_values=variables)

        # Add issues to our list
        issues_data = result["issues"]["nodes"]
        all_issues.extend([Issue(**data) for data in issues_data])

        # Check if there are more pages
        page_info = result["issues"]["pageInfo"]
        has_next = page_info["hasNextPage"]
        cursor = page_info["endCursor"]

    return all_issues


# Example 6: Error handling
def safe_get_issue(issue_id: str) -> Issue | None:
    """Get an issue with error handling."""
    try:
        query = gql(ISSUE_QUERY)
        result = client.execute(query, variable_values={"id": issue_id})

        if result.get("issue"):
            return Issue(**result["issue"])
        print(f"Issue {issue_id} not found")
        return None

    except LinearAPIError as e:
        print(f"Error fetching issue: {e}")
        return None


# Example 7: Async client usage (with httpx in the future)
# This shows the pattern that will be used for async support
"""
from gql.transport.httpx import HTTPXAsyncTransport
import asyncio

async def async_get_issue(issue_id: str) -> Issue:
    async with Client(
        transport=HTTPXAsyncTransport(
            url="https://api.linear.app/graphql",
            headers={"Authorization": f"Bearer {api_key}"},
        ),
        fetch_schema_from_transport=True,
    ) as session:
        query = gql(ISSUE_QUERY)
        result = await session.execute(query, variable_values={"id": issue_id})
        return Issue(**result["issue"])

# Usage
# issue = asyncio.run(async_get_issue("EX-1234"))
"""


# Example 8: Using the raw GraphQL client for custom queries
def execute_custom_query(query_str: str, variables: Optional[dict] = None) -> dict:
    """Execute a custom GraphQL query."""
    query = gql(query_str)
    return client.execute(query, variable_values=variables or {})


# Usage examples (these would normally be in the LinearClient)
if __name__ == "__main__":
    # Note: These are examples and won't run without a valid API key

    # Get a single issue
    # issue = get_issue("EX-1234")
    # print(f"Issue: {issue.title}")

    # List high priority issues
    # urgent_issues = list_team_issues("team_123", priority=2)
    # print(f"Found {len(urgent_issues)} urgent issues")

    # Create a new issue
    # new_issue = create_issue(
    #     title="Implement dark mode",
    #     team_id="team_123",
    #     description="Add dark mode support throughout the app"
    # )
    # print(f"Created: {new_issue.identifier}")

    print("GraphQL integration examples - see code for usage patterns")
