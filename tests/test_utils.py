"""Test utilities and helpers for PyLinear tests."""

from datetime import date, datetime
from typing import Any, Optional

from linear_sdk.models.issue import Issue
from linear_sdk.models.user import Team, User


def create_mock_graphql_response(
    data: Optional[dict[str, Any]] = None,
    errors: Optional[list[dict[str, Any]]] = None,
) -> dict[str, Any]:
    """Create a mock GraphQL response.

    Args:
        data: The data portion of the response
        errors: Optional list of GraphQL errors

    Returns:
        A properly formatted GraphQL response
    """
    response = {}

    if data is not None:
        response["data"] = data

    if errors is not None:
        response["errors"] = errors

    return response


def create_mock_connection(
    nodes: list[dict[str, Any]],
    has_next: bool = False,
    has_previous: bool = False,
    start_cursor: str = "start",
    end_cursor: str = "end",
) -> dict[str, Any]:
    """Create a mock GraphQL connection response.

    Args:
        nodes: List of node data
        has_next: Whether there's a next page
        has_previous: Whether there's a previous page
        start_cursor: Start cursor value
        end_cursor: End cursor value

    Returns:
        A properly formatted connection object
    """
    return {
        "nodes": nodes,
        "pageInfo": {
            "hasNextPage": has_next,
            "hasPreviousPage": has_previous,
            "startCursor": start_cursor,
            "endCursor": end_cursor,
        },
    }


def create_mock_issue(
    identifier: str = "EX-1234",
    title: str = "Test Issue",
    **kwargs,
) -> dict[str, Any]:
    """Create mock issue data.

    Args:
        identifier: Issue identifier
        title: Issue title
        **kwargs: Additional fields to override

    Returns:
        Mock issue data dictionary
    """
    base_data = {
        "id": f"issue_{identifier.lower().replace('-', '_')}",
        "identifier": identifier,
        "title": title,
        "description": kwargs.get("description", "Test issue description"),
        "url": f"https://linear.app/team/issue/{identifier}",
        "branchName": f"{identifier.lower()}-{title.lower().replace(' ', '-')}",
        "priority": kwargs.get("priority", 3),
        "priorityLabel": kwargs.get("priorityLabel", "Normal"),
        "estimate": kwargs.get("estimate"),
        "sortOrder": kwargs.get("sortOrder", 1000.0),
        "subIssueCount": kwargs.get("subIssueCount", 0),
        "commentCount": kwargs.get("commentCount", 0),
        "attachmentCount": kwargs.get("attachmentCount", 0),
        "customerTicketCount": kwargs.get("customerTicketCount", 0),
        "createdAt": kwargs.get("createdAt", "2024-01-01T00:00:00.000Z"),
        "updatedAt": kwargs.get("updatedAt", "2024-01-01T12:00:00.000Z"),
        "state": kwargs.get(
            "state",
            {
                "id": "state_todo",
                "name": "Todo",
                "type": "unstarted",
                "color": "#e2e2e2",
                "position": 1.0,
                "issueCount": 10,
                "createdAt": "2023-01-01T00:00:00.000Z",
                "updatedAt": "2023-01-01T00:00:00.000Z",
            },
        ),
        "team": kwargs.get(
            "team",
            {
                "id": "team_123",
                "key": "EX",
                "name": "Example Team",
                "createdAt": "2023-01-01T00:00:00.000Z",
                "updatedAt": "2023-01-01T00:00:00.000Z",
            },
        ),
        "creator": kwargs.get(
            "creator",
            {
                "id": "user_creator",
                "email": "creator@example.com",
                "name": "Issue Creator",
                "displayName": "Creator",
                "active": True,
                "admin": False,
                "guest": False,
                "isMe": False,
                "createdAt": "2023-01-01T00:00:00.000Z",
                "updatedAt": "2023-01-01T00:00:00.000Z",
            },
        ),
        "assignee": kwargs.get("assignee"),
        "labels": kwargs.get("labels", {"nodes": []}),
    }

    # Update with any additional kwargs not already set
    for key, value in kwargs.items():
        if key not in base_data:
            base_data[key] = value

    return base_data


def create_mock_user(
    email: str = "test@example.com",
    name: str = "Test User",
    **kwargs,
) -> dict[str, Any]:
    """Create mock user data."""
    return {
        "id": kwargs.get("id", f"user_{email.split('@')[0]}"),
        "email": email,
        "name": name,
        "displayName": kwargs.get("displayName", name.split()[0]),
        "avatarUrl": kwargs.get("avatarUrl"),
        "active": kwargs.get("active", True),
        "admin": kwargs.get("admin", False),
        "guest": kwargs.get("guest", False),
        "isMe": kwargs.get("isMe", False),
        "timezone": kwargs.get("timezone", "UTC"),
        "assignedIssueCount": kwargs.get("assignedIssueCount", 0),
        "createdIssueCount": kwargs.get("createdIssueCount", 0),
        "createdAt": kwargs.get("createdAt", "2023-01-01T00:00:00.000Z"),
        "updatedAt": kwargs.get("updatedAt", "2024-01-01T00:00:00.000Z"),
    }


def create_mock_team(
    key: str = "EX",
    name: str = "Example Team",
    **kwargs,
) -> dict[str, Any]:
    """Create mock team data."""
    return {
        "id": kwargs.get("id", f"team_{key.lower()}"),
        "key": key,
        "name": name,
        "description": kwargs.get("description", f"{name} description"),
        "icon": kwargs.get("icon", "🏆"),
        "color": kwargs.get("color", "#5e6ad2"),
        "private": kwargs.get("private", False),
        "timezone": kwargs.get("timezone", "UTC"),
        "issueCount": kwargs.get("issueCount", 0),
        "projectCount": kwargs.get("projectCount", 0),
        "cycleEnabled": kwargs.get("cycleEnabled", True),
        "cycleStartDay": kwargs.get("cycleStartDay", 1),
        "cycleDuration": kwargs.get("cycleDuration", 14),
        "issueEstimationType": kwargs.get("issueEstimationType", "points"),
        "createdAt": kwargs.get("createdAt", "2023-01-01T00:00:00.000Z"),
        "updatedAt": kwargs.get("updatedAt", "2024-01-01T00:00:00.000Z"),
    }


def create_mock_project(
    name: str = "Test Project",
    **kwargs,
) -> dict[str, Any]:
    """Create mock project data."""
    return {
        "id": kwargs.get("id", f"proj_{name.lower().replace(' ', '_')}"),
        "name": name,
        "description": kwargs.get("description", f"{name} description"),
        "url": kwargs.get(
            "url", f"https://linear.app/team/project/{name.lower().replace(' ', '-')}",
        ),
        "state": kwargs.get("state", "planned"),
        "startDate": kwargs.get("startDate"),
        "targetDate": kwargs.get("targetDate"),
        "progress": kwargs.get("progress", 0.0),
        "scope": kwargs.get("scope", 0.0),
        "completedScope": kwargs.get("completedScope", 0.0),
        "issueCount": kwargs.get("issueCount", 0),
        "completedIssueCount": kwargs.get("completedIssueCount", 0),
        "autoArchiveIn": kwargs.get("autoArchiveIn", -1),
        "sortOrder": kwargs.get("sortOrder", 1000.0),
        "createdAt": kwargs.get("createdAt", "2024-01-01T00:00:00.000Z"),
        "updatedAt": kwargs.get("updatedAt", "2024-01-15T00:00:00.000Z"),
        "team": kwargs.get("team", create_mock_team()),
    }


def assert_valid_issue(issue: Issue) -> None:
    """Assert that an issue object is valid.

    Args:
        issue: Issue object to validate

    Raises:
        AssertionError: If the issue is invalid
    """
    assert isinstance(issue, Issue)
    assert issue.id is not None
    assert issue.identifier is not None
    assert issue.title is not None
    assert issue.url is not None
    assert 0 <= issue.priority <= 4
    assert isinstance(issue.created_at, datetime)
    assert isinstance(issue.updated_at, datetime)

    # Check relationships
    assert issue.creator is not None
    assert isinstance(issue.creator, User)
    assert issue.team is not None
    assert isinstance(issue.team, Team)

    # Check optional dates
    if issue.due_date:
        assert isinstance(issue.due_date, date)
    if issue.started_at:
        assert isinstance(issue.started_at, datetime)
    if issue.completed_at:
        assert isinstance(issue.completed_at, datetime)


def compare_issues(issue1: Issue, issue2: Issue) -> bool:
    """Compare two issues for equality (by ID).

    Args:
        issue1: First issue
        issue2: Second issue

    Returns:
        True if issues have the same ID
    """
    return issue1.id == issue2.id


def filter_sensitive_data(data: dict[str, Any]) -> dict[str, Any]:
    """Filter sensitive data from a dictionary.

    Args:
        data: Dictionary potentially containing sensitive data

    Returns:
        Dictionary with sensitive data replaced
    """
    sensitive_keys = ["apiKey", "token", "authorization", "password", "secret"]

    def _filter_dict(d: dict[str, Any]) -> dict[str, Any]:
        filtered = {}
        for key, value in d.items():
            if any(sensitive in key.lower() for sensitive in sensitive_keys):
                filtered[key] = "REDACTED"
            elif isinstance(value, dict):
                filtered[key] = _filter_dict(value)
            elif isinstance(value, list):
                filtered[key] = [
                    _filter_dict(item) if isinstance(item, dict) else item for item in value
                ]
            else:
                filtered[key] = value
        return filtered

    return _filter_dict(data)


def load_cassette_data(cassette_path: str) -> dict[str, Any]:
    """Load and parse cassette data for inspection.

    Args:
        cassette_path: Path to the cassette file

    Returns:
        Parsed cassette data
    """
    import yaml

    with open(cassette_path) as f:
        return yaml.safe_load(f)


def create_test_cassette(
    interactions: list[dict[str, Any]],
    cassette_path: str,
) -> None:
    """Create a test cassette file.

    Args:
        interactions: List of HTTP interactions
        cassette_path: Where to save the cassette
    """
    import yaml

    cassette_data = {
        "version": 1,
        "interactions": interactions,
    }

    with open(cassette_path, "w") as f:
        yaml.dump(cassette_data, f, default_flow_style=False)
