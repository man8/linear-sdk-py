"""Unit tests for custom exceptions."""

import pytest

from linear_sdk.exceptions import (
    AuthenticationError,
    GraphQLError,
    LinearAPIError,
    NetworkError,
    RateLimitError,
    ReadOnlyError,
)


@pytest.mark.unit
class TestExceptions:
    """Test cases for custom exceptions."""

    def test_linear_api_error(self):
        """Test LinearAPIError with all attributes."""
        error = LinearAPIError(
            message="Test error", status_code=400, response={"error": "Bad request"},
        )

        assert str(error) == "Test error"
        assert error.status_code == 400
        assert error.response == {"error": "Bad request"}

    def test_authentication_error(self):
        """Test AuthenticationError inherits from LinearAPIError."""
        error = AuthenticationError("Invalid token")

        assert isinstance(error, LinearAPIError)
        assert str(error) == "Invalid token"

    def test_rate_limit_error(self):
        """Test RateLimitError with retry_after."""
        error = RateLimitError(message="Rate limit exceeded", retry_after=60, status_code=429)

        assert isinstance(error, LinearAPIError)
        assert error.retry_after == 60
        assert error.status_code == 429

    def test_read_only_error_default_message(self):
        """Test ReadOnlyError with default message."""
        error = ReadOnlyError()

        assert str(error) == "Operation not allowed in dry-run mode"

    def test_read_only_error_custom_message(self):
        """Test ReadOnlyError with custom message."""
        error = ReadOnlyError("Cannot create issue in read-only mode")

        assert str(error) == "Cannot create issue in read-only mode"

    def test_graphql_error_with_errors(self):
        """Test GraphQLError with error details."""
        graphql_errors = [
            {"message": "Field error", "path": ["user", "email"]},
            {"message": "Another error", "path": ["issue", "title"]},
        ]

        error = GraphQLError(message="GraphQL request failed", errors=graphql_errors)

        assert isinstance(error, LinearAPIError)
        assert len(error.errors) == 2
        assert error.errors[0]["message"] == "Field error"

    def test_network_error(self):
        """Test NetworkError."""
        error = NetworkError("Connection timeout")

        assert isinstance(error, LinearAPIError)
        assert str(error) == "Connection timeout"

    def test_exception_hierarchy(self):
        """Test that all exceptions inherit from LinearAPIError."""
        exceptions = [
            AuthenticationError("test"),
            RateLimitError("test"),
            ReadOnlyError("test"),
            GraphQLError("test"),
            NetworkError("test"),
        ]

        for exc in exceptions:
            assert isinstance(exc, LinearAPIError)
            assert isinstance(exc, Exception)
