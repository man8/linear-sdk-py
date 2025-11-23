"""Constants and enums for PyLinear."""

from enum import Enum


class IssueState(str, Enum):
    """Issue workflow states."""

    BACKLOG = "backlog"
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    IN_REVIEW = "in_review"
    DONE = "done"
    CANCELED = "canceled"


class ProjectState(str, Enum):
    """Project states."""

    PLANNED = "planned"
    STARTED = "started"
    PAUSED = "paused"
    COMPLETED = "completed"
    CANCELED = "canceled"


class IssuePriority(int, Enum):
    """Issue priority levels."""

    NO_PRIORITY = 0
    URGENT = 1
    HIGH = 2
    NORMAL = 3
    LOW = 4


class RelationType(str, Enum):
    """Issue relationship types."""

    BLOCKS = "blocks"
    BLOCKED_BY = "blocked_by"
    RELATES_TO = "relates_to"
    DUPLICATES = "duplicates"
    DUPLICATE_OF = "duplicate_of"


class CycleType(str, Enum):
    """Cycle filter types."""

    CURRENT = "current"
    PREVIOUS = "previous"
    NEXT = "next"
    ALL = "all"


class UserRole(str, Enum):
    """User roles in Linear."""

    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"


# Pagination
DEFAULT_PAGE_SIZE = 50
MAX_PAGE_SIZE = 250

# Rate limiting
DEFAULT_RATE_LIMIT_CALLS = 1000
DEFAULT_RATE_LIMIT_PERIOD = 3600  # 1 hour

# API
LINEAR_API_URL = "https://api.linear.app/graphql"
USER_AGENT = "PyLinear/0.1.0"
