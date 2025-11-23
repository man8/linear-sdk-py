"""Custom exceptions for PyLinear."""

from typing import Any, Optional


class LinearAPIError(Exception):
    """Base exception for all Linear API errors."""

    def __init__(
        self,
        message: str,
        status_code: Optional[int] = None,
        response: Optional[dict[str, Any]] = None,
    ):
        super().__init__(message)
        self.status_code = status_code
        self.response = response


class AuthenticationError(LinearAPIError):
    """Raised when authentication fails (invalid token)."""



class AuthorizationError(LinearAPIError):
    """Raised when authorization fails (insufficient permissions)."""



class NotFoundError(LinearAPIError):
    """Raised when a requested resource is not found."""



class ValidationError(LinearAPIError):
    """Raised when input validation fails."""



class RateLimitError(LinearAPIError):
    """Raised when rate limit is exceeded."""

    def __init__(
        self,
        message: str,
        retry_after: Optional[int] = None,
        status_code: Optional[int] = None,
        response: Optional[dict[str, Any]] = None,
    ):
        super().__init__(message, status_code, response)
        self.retry_after = retry_after


class ReadOnlyError(LinearAPIError):
    """Raised when a write operation is attempted in dry-run mode."""

    def __init__(self, message: str = "Operation not allowed in dry-run mode"):
        super().__init__(message)


class NetworkError(LinearAPIError):
    """Raised when a network error occurs."""



class GraphQLError(LinearAPIError):
    """Raised when a GraphQL error occurs."""

    def __init__(
        self,
        message: str,
        errors: Optional[list[dict[str, Any]]] = None,
        status_code: Optional[int] = None,
        response: Optional[dict[str, Any]] = None,
    ):
        super().__init__(message, status_code, response)
        self.errors = errors or []
