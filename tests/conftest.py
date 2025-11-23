"""PyTest configuration and fixtures for PyLinear tests."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Optional

import pytest
from linear_sdk import LinearClient

# pytest-recorder uses vcrpy under the hood, no plugin needed


def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "integration: mark test as integration test requiring API access",
    )
    config.addinivalue_line("markers", "unit: mark test as unit test (no external dependencies)")
    config.addinivalue_line(
        "markers", "read_only: mark test as read-only (safe to run against real API)",
    )
    config.addinivalue_line(
        "markers", "write: mark test as write operation (requires special handling)",
    )


@pytest.fixture
def vcr_config():
    """Configure VCR for recording HTTP interactions (only secret filtering)."""
    return {
        # Filter out sensitive headers/secrets only
        "filter_headers": [
            ("authorization", "Bearer REDACTED"),
            ("x-api-key", "REDACTED"),
        ],
        "filter_query_parameters": [
            ("api_key", "REDACTED"),
            ("token", "REDACTED"),
        ],
        "filter_post_data_parameters": [
            ("api_key", "REDACTED"),
            ("token", "REDACTED"),
        ],
        # Match requests on method, URI, and body
        "match_on": ["method", "uri", "body"],
        # Decode compressed responses
        "decode_compressed_response": True,
        # Pretty-print cassettes for readability
        "serializer": "yaml",
        # Allow requests to localhost for testing
        "ignore_localhost": False,
        # Cassette dir
        "cassette_library_dir": "tests/cassettes",
    }


@pytest.fixture
def linear_api_key():
    """Get Linear API key from environment or use test token."""
    # For tests, we'll use a dummy token that will be filtered out
    # In real usage, this would come from environment
    return os.environ.get("LINEAR_API_KEY", "test_token_will_be_filtered")


@pytest.fixture
def mock_issue_data():
    """Provide mock issue data for testing."""
    return {
        "id": "issue_123",
        "identifier": "EX-1234",
        "title": "Test Issue",
        "description": "This is a test issue",
        "url": "https://linear.app/team/issue/EX-1234",
        "branchName": "ex-1234-test-issue",
        "priority": 2,
        "priorityLabel": "High",
        "estimate": 3.0,
        "sortOrder": 1234.5,
        "subIssueCount": 0,
        "commentCount": 2,
        "attachmentCount": 1,
        "customerTicketCount": 0,
        "createdAt": "2024-01-01T00:00:00.000Z",
        "updatedAt": "2024-01-01T12:00:00.000Z",
        "state": {
            "id": "state_123",
            "name": "In Progress",
            "type": "started",
            "color": "#f2c94c",
            "position": 2.0,
            "issueCount": 42,
            "createdAt": "2023-01-01T00:00:00.000Z",
            "updatedAt": "2023-01-01T00:00:00.000Z",
            "team": {
                "id": "team_123",
                "key": "EX",
                "name": "Example Team",
                "createdAt": "2023-01-01T00:00:00.000Z",
                "updatedAt": "2023-01-01T00:00:00.000Z",
            },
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
            "isMe": False,
            "createdAt": "2023-01-01T00:00:00.000Z",
            "updatedAt": "2023-01-01T00:00:00.000Z",
        },
        "labels": [],
    }


@pytest.fixture
def mock_user_data():
    """Provide mock user data for testing."""
    return {
        "id": "user_123",
        "email": "test@example.com",
        "name": "Test User",
        "displayName": "Test",
        "avatarUrl": "https://example.com/avatar.jpg",
        "active": True,
        "admin": False,
        "guest": False,
        "isMe": True,
        "timezone": "America/New_York",
        "description": "Test user account",
        "statusEmoji": "🚀",
        "statusLabel": "Working",
        "statusUntilAt": None,
        "disableReason": None,
        "inviteHash": None,
        "assignedIssueCount": 5,
        "createdIssueCount": 10,
        "createdAt": "2023-01-01T00:00:00.000Z",
        "updatedAt": "2024-01-01T00:00:00.000Z",
    }


@pytest.fixture
def mock_team_data():
    """Provide mock team data for testing."""
    return {
        "id": "team_123",
        "key": "EX",
        "name": "Example Team",
        "description": "An example team for testing",
        "icon": "🏆",
        "color": "#5e6ad2",
        "private": False,
        "timezone": "UTC",
        "issueCount": 150,
        "projectCount": 12,
        "cycleEnabled": True,
        "cycleStartDay": 1,  # Monday
        "cycleDuration": 14,  # 2 weeks
        "cycleCooldownTime": 0,
        "cycleIssueAutoAssignStarted": True,
        "cycleIssueAutoAssignCompleted": True,
        "cycleLockToActive": False,
        "issueEstimationType": "points",
        "issueEstimationExtended": False,
        "issueEstimationAllowZero": False,
        "issueOrderingNoPriorityFirst": False,
        "defaultIssueEstimate": 1.0,
        "triageEnabled": False,
        "createdAt": "2023-01-01T00:00:00.000Z",
        "updatedAt": "2024-01-01T00:00:00.000Z",
    }


@pytest.fixture
def mock_project_data():
    """Provide mock project data for testing."""
    return {
        "id": "proj_123",
        "name": "Q1 2024 Features",
        "description": "Features planned for Q1 2024",
        "url": "https://linear.app/team/project/q1-2024-features",
        "state": "started",
        "startDate": "2024-01-01",
        "targetDate": "2024-03-31",
        "progress": 25.0,
        "scope": 100.0,
        "completedScope": 25.0,
        "slackStartedScope": 0.0,
        "slackCompletedScope": 0.0,
        "issueCount": 20,
        "completedIssueCount": 5,
        "autoArchiveIn": -1,
        "sortOrder": 1000.0,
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


@pytest.fixture
def mock_graphql_response():
    """Create a mock GraphQL response factory."""

    def _make_response(data: dict[str, Any], errors: Optional[list[dict]] = None):
        """Create a GraphQL response with optional errors."""
        response = {"data": data}
        if errors:
            response["errors"] = errors
        return response

    return _make_response


@pytest.fixture
def mock_connection_response():
    """Create a mock connection response factory."""

    def _make_connection(nodes: list[dict], has_next: bool = False, cursor: Optional[str] = None):
        """Create a GraphQL connection response."""
        return {
            "nodes": nodes,
            "pageInfo": {
                "hasNextPage": has_next,
                "hasPreviousPage": False,
                "startCursor": "cursor_start",
                "endCursor": cursor or "cursor_end",
            },
        }

    return _make_connection


def read_only_client(linear_api_key):
    """Create a read-only Linear client for testing."""
    return LinearClient(api_key=linear_api_key, read_only=True)


@pytest.fixture
def linear_client(linear_api_key):
    """Create a Linear client in default (read-only) mode."""
    return LinearClient(api_key=linear_api_key)


@pytest.fixture
def cassette_dir(request):
    """Get cassette directory for the current test."""
    # Get the test file path
    test_file = Path(request.node.fspath)
    test_dir = test_file.parent

    # Create cassette directory structure matching test structure
    cassette_base = test_dir.parent / "cassettes"
    relative_path = test_dir.relative_to(test_dir.parent)

    cassette_path = cassette_base / relative_path / test_file.stem
    cassette_path.mkdir(parents=True, exist_ok=True)

    return cassette_path


@pytest.fixture
def record_mode(request):
    """Determine VCR record mode based on environment and markers."""
    # Check if we're in CI or explicitly want to use cassettes
    use_cassettes = os.environ.get("USE_CASSETTES", "true").lower() == "true"
    ci_environment = os.environ.get("CI", "false").lower() == "true"

    # In CI, always use existing cassettes
    if ci_environment or request.node.get_closest_marker("write"):
        return "none"
    # For read-only operations, allow recording if not using cassettes
    if not use_cassettes and request.node.get_closest_marker("read_only"):
        return "new_episodes"
    # Default to using existing cassettes
    return "once"


# Skip integration tests if no API key is available
def pytest_collection_modifyitems(config, items):
    """Modify test collection to skip integration tests without API key."""
    if not os.environ.get("LINEAR_API_KEY"):
        skip_integration = pytest.mark.skip(reason="No LINEAR_API_KEY environment variable set")
        for item in items:
            if "integration" in item.keywords:
                item.add_marker(skip_integration)
