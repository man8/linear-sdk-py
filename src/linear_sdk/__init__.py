"""PyLinear - A modern Python client for the Linear API.

PyLinear provides a clean, type-safe interface for interacting with Linear's
issue tracking system through their GraphQL API.
"""

# Import main client
from .client import LinearClient

# Import exceptions
from .exceptions import (
    AuthenticationError,
    GraphQLError,
    LinearAPIError,
    NetworkError,
    RateLimitError,
    ReadOnlyError,
)
from .models.cycle import Cycle

# Import models
from .models.issue import Issue, IssueCreateInput, IssueUpdateInput
from .models.label import Label
from .models.project import Milestone, Project
from .models.user import Team, User
from .models.workflow import WorkflowState

# Import builders
from .queries.builders import IssueFilterBuilder, ProjectFilterBuilder

__version__ = "0.1.0"
__author__ = "man8"
__email__ = "louis@man8.com"  # FIXME found out where this will be used and consider whether I want to publish it or set another addrees

__all__ = [
    "AuthenticationError",
    "Cycle",
    "GraphQLError",
    # Models
    "Issue",
    "IssueCreateInput",
    # Builders
    "IssueFilterBuilder",
    "IssueUpdateInput",
    "Label",
    # Exceptions
    "LinearAPIError",
    # Client
    "LinearClient",
    "Milestone",
    "NetworkError",
    "Project",
    "ProjectFilterBuilder",
    "RateLimitError",
    "ReadOnlyError",
    "Team",
    "User",
    "WorkflowState",
]
