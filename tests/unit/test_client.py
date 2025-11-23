"""Unit tests for LinearClient."""

from unittest.mock import patch

import pytest

from linear_sdk import LinearClient
from linear_sdk.exceptions import ReadOnlyError


@pytest.mark.unit
class TestLinearClient:
    """Test cases for LinearClient initialization and configuration."""

    def test_init_default_dry_run(self):
        """Test that client defaults to non-dry-run mode."""
        client = LinearClient(api_key="test_key")
        assert client.dry_run is False

    def test_init_dry_run(self):
        """Test creating client in dry-run mode."""
        client = LinearClient(api_key="test_key", dry_run=True)
        assert client.dry_run is True

    def test_init_missing_api_key(self):
        """Test that missing API key raises ValueError."""
        with pytest.raises(ValueError, match="API key must be provided") as exc_info:
            LinearClient()
        assert "API key must be provided" in str(exc_info.value)

    def test_init_from_environment(self, monkeypatch):
        """Test loading API key from environment variable."""
        monkeypatch.setenv("LINEAR_API_KEY", "env_key")
        client = LinearClient()
        assert client._api_key == "env_key"

    def test_create_issue_dry_run_error(self):
        """Test that create_issue raises ReadOnlyError in dry-run mode."""
        client = LinearClient(api_key="test_key", dry_run=True)

        with pytest.raises(ReadOnlyError):
            client.create_issue(title="Test", team_id="team_123")

    def test_update_issue_dry_run_error(self):
        """Test that update_issue raises ReadOnlyError in dry-run mode."""
        client = LinearClient(api_key="test_key", dry_run=True)

        with pytest.raises(ReadOnlyError):
            client.update_issue("issue_123", title="Updated")

    def test_add_comment_dry_run_error(self):
        """Test that add_comment raises ReadOnlyError in dry-run mode."""
        client = LinearClient(api_key="test_key", dry_run=True)

        with pytest.raises(ReadOnlyError):
            client.add_comment("issue_123", "Test comment")

    def test_execute_mutation_dry_run_error(self):
        """Test that _execute_mutation raises ReadOnlyError in dry-run mode."""
        client = LinearClient(api_key="test_key", dry_run=True)

        with pytest.raises(ReadOnlyError):
            client._execute_mutation("mutation { test }")

    def test_get_issue_allowed_dry_run(self):
        """Test that get_issue works in dry-run mode."""
        client = LinearClient(api_key="test_key", dry_run=True)

        # Mock the rate limiter context manager
        with patch.object(client, "_rate_limiter"):
            # Mock the execute_query method
            with patch.object(client, "_execute_query") as mock_execute:
                mock_execute.return_value = {
                    "issue": {
                        "id": "issue_123",
                        "identifier": "EX-1234",
                        "title": "Test Issue",
                        "url": "https://linear.app/team/issue/EX-1234",
                        "createdAt": "2024-01-01T00:00:00.000Z",
                        "updatedAt": "2024-01-01T12:00:00.000Z",
                        "state": {
                            "id": "state_123",
                            "name": "Todo",
                            "type": "unstarted",
                            "color": "#e2e2e2",
                            "position": 1.0,
                            "issueCount": 10,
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
                            "email": "test@example.com",
                            "name": "Test User",
                            "displayName": "Test",
                            "createdAt": "2023-01-01T00:00:00.000Z",
                            "updatedAt": "2023-01-01T00:00:00.000Z",
                        },
                        "labels": [],
                    },
                }

                issue = client.get_issue("EX-1234")
                assert issue is not None
                assert issue.identifier == "EX-1234"

    def test_execute_query_allowed_dry_run(self):
        """Test that _execute_query works in dry-run mode."""
        client = LinearClient(api_key="test_key", dry_run=True)

        # Mock the rate limiter context manager
        with patch.object(client, "_rate_limiter"):
            # Mock the GraphQL client
            with patch.object(client._client, "execute") as mock_execute:
                mock_execute.return_value = {"data": "test"}

                result = client._execute_query("query { test }")
                assert result == {"data": "test"}
