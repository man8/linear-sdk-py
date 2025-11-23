"""Linear API client implementation."""

from __future__ import annotations

import os
from datetime import timedelta
from typing import Any

from easylimit import RateLimiter
from gql import Client, gql
from gql.transport.httpx import HTTPXTransport
from httpx import Timeout

from .exceptions import (
    AuthenticationError,
    GraphQLError,
    LinearAPIError,
    NetworkError,
    RateLimitError,
    ReadOnlyError,
)
from .models.issue import Issue, IssueCreateInput
from .models.project import Project
from .models.user import Team, User
from .operations import (
    CommentOperations,
    MilestoneOperations,
    WorkflowOperations,
)
from .queries import issue_queries, project_queries, user_queries
from .queries.builders import IssueFilterBuilder

# HTTP status codes
STATUS_UNAUTHORIZED = 401
STATUS_TOO_MANY_REQUESTS = 429
STATUS_SERVER_ERROR = 500


class LinearClient:
    """Main client for interacting with the Linear API.

    Supports a dry-run mode for testing that prevents any write operations,
    useful when testing scripts or validating workflows.

    Example:
        >>> # Normal operation (respects token permissions)
        >>> client = LinearClient(api_key="your_key")
        >>> viewer = client.get_viewer()
        >>>
        >>> # Dry-run mode (blocks all mutations regardless of token)
        >>> test_client = LinearClient(api_key="your_key", dry_run=True)
        >>> # This will raise an error even with a write-enabled token:
        >>> test_client.create_issue(title="Test", team_id="team_123")
    """

    def __init__(
        self,
        api_key: str | None = None,
        api_url: str = "https://api.linear.app/graphql",
        *,
        dry_run: bool = False,
        timeout: float = 30.0,
        rate_limit_calls: int = 1200,  # Conservative default (Linear allows 1500/hour)
        rate_limit_period: float = 3600.0,
    ):
        """Initialize the Linear client.

        Args:
            api_key: Linear API key. If not provided, will try to read from
                    LINEAR_API_KEY environment variable. For read-only access,
                    use a Linear token with "Read" permissions.
            api_url: Linear GraphQL API endpoint
            dry_run: Whether to operate in dry-run mode, blocking all mutations
                    regardless of token permissions (default: False)
            timeout: Request timeout in seconds
            rate_limit_calls: Maximum number of calls per period (default: 1200/hour)
            rate_limit_period: Rate limit period in seconds (default: 3600)

        Raises:
            ValueError: If no API key is provided
        """
        # Get API key
        self._api_key = api_key or os.environ.get("LINEAR_API_KEY")
        if not self._api_key:
            msg = (
                "API key must be provided either as parameter or through "
                "LINEAR_API_KEY environment variable"
            )
            raise ValueError(msg)

        # Store configuration
        self._api_url = api_url
        self._dry_run = dry_run
        self._timeout = timeout

        # Set up rate limiter with the new limit/period API
        self._rate_limiter = RateLimiter(
            limit=rate_limit_calls,
            period=timedelta(seconds=rate_limit_period),
        )

        # Initialize GraphQL client
        self._transport = HTTPXTransport(
            url=self._api_url,
            headers={
                "Authorization": self._api_key,  # Linear doesn't use Bearer prefix
                "Content-Type": "application/json",
            },
            timeout=Timeout(timeout),
        )

        self._client = Client(
            transport=self._transport,
            fetch_schema_from_transport=False,
        )

        # Initialize operations
        self.comments = CommentOperations(self)
        self.milestones = MilestoneOperations(self)
        self.workflows = WorkflowOperations(self)

    @property
    def dry_run(self) -> bool:
        """Check if client is in dry-run mode."""
        return self._dry_run

    def _execute_query(
        self,
        query: str,
        variables: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Execute a GraphQL query.

        Args:
            query: GraphQL query string
            variables: Query variables

        Returns:
            Query response data

        Raises:
            Various exceptions based on response
        """
        # Apply rate limiting to the actual API call
        with self._rate_limiter:
            try:
                # Parse and execute query
                document = gql(query)
                return self._client.execute(
                    document,
                    variable_values=variables or {},
                )


            except Exception as e:
                # Handle different error types
                if hasattr(e, "response") and hasattr(e.response, "status_code"):
                    status = e.response.status_code

                    if status == STATUS_UNAUTHORIZED:
                        raise AuthenticationError("unauthorized") from e
                    if status == STATUS_TOO_MANY_REQUESTS:
                        retry_after = e.response.headers.get("X-RateLimit-Reset", 60)
                        raise RateLimitError(
                            "rate_limited",
                            retry_after=int(retry_after),
                            status_code=STATUS_TOO_MANY_REQUESTS,
                        ) from e
                    if status >= STATUS_SERVER_ERROR:
                        raise LinearAPIError("server_error", status_code=status) from e

                # GraphQL errors
                if hasattr(e, "errors") and e.errors:
                    # Check for authentication errors in GraphQL response
                    for error in e.errors:
                        if isinstance(error, dict):
                            error_type = error.get("extensions", {}).get("type", "")
                            if "authentication" in error_type.lower():
                                raise AuthenticationError("authentication_failed") from e
                    raise GraphQLError("graphql_error", errors=e.errors) from e

                # Network errors
                if "timeout" in str(e).lower():
                    raise NetworkError("timeout") from e

                # Re-raise unknown errors
                raise LinearAPIError("unexpected_error") from e

    def _execute_mutation(
        self,
        mutation: str,
        variables: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Execute a GraphQL mutation.

        Args:
            mutation: GraphQL mutation string
            variables: Mutation variables

        Returns:
            Mutation response data

        Raises:
            ReadOnlyError: If client is in dry-run mode
        """
        if self._dry_run:
            raise ReadOnlyError

        return self._execute_query(mutation, variables)

    # User operations
    def get_viewer(self) -> User:
        """Get the current authenticated user.

        Returns:
            The authenticated user
        """
        response = self._execute_query(user_queries.VIEWER_QUERY)
        return User(**response["viewer"])

    def get_user(self, user_id: str) -> User | None:
        """Get a user by ID.

        Args:
            user_id: The user's ID

        Returns:
            The user, or None if not found
        """
        response = self._execute_query(
            user_queries.USER_QUERY,
            {"id": user_id},
        )

        if response["user"]:
            return User(**response["user"])
        return None

    # Team operations
    def list_teams(
        self,
        limit: int = 50,
        cursor: str | None = None,
    ) -> list[Team]:
        """List all teams.

        Args:
            limit: Maximum number of teams to return
            cursor: Cursor for pagination

        Returns:
            List of teams
        """
        variables = {"first": limit}
        if cursor:
            variables["after"] = cursor

        response = self._execute_query(user_queries.TEAMS_QUERY, variables)
        teams_data = response["teams"]["nodes"]

        return [Team(**data) for data in teams_data]

    def get_team(self, team_id: str) -> Team | None:
        """Get a team by ID.

        Args:
            team_id: The team's ID

        Returns:
            The team, or None if not found
        """
        response = self._execute_query(
            user_queries.TEAM_QUERY,
            {"id": team_id},
        )

        if response["team"]:
            return Team(**response["team"])
        return None

    # Issue operations
    def get_issue(self, issue_id: str) -> Issue | None:
        """Get an issue by ID or identifier.

        Args:
            issue_id: The issue's ID or identifier (e.g., "EX-1234")

        Returns:
            The issue, or None if not found
        """
        response = self._execute_query(
            issue_queries.ISSUE_QUERY,
            {"id": issue_id},
        )

        if response["issue"]:
            return Issue(**response["issue"])
        return None

    def list_issues(
        self,
        team_id: str | None = None,
        state_type: str | None = None,
        priority: int | None = None,
        priority_gte: int | None = None,
        assignee_id: str | None = None,
        *,
        has_due_date: bool | None = None,
        labels: list[str] | None = None,
        project_id: str | None = None,
        limit: int = 50,
        cursor: str | None = None,
        issue_filter: dict[str, Any] | None = None,
    ) -> list[Issue]:
        """List issues with optional filters.

        Args:
            team_id: Filter by team ID
            state_type: Filter by state type (e.g., "started", "completed")
            priority: Filter by exact priority (0-4)
            priority_gte: Filter by minimum priority
            assignee_id: Filter by assignee ID (None for unassigned)
            has_due_date: Filter by presence of due date
            labels: Filter by label IDs/names
            project_id: Filter by project ID
            limit: Maximum number of issues to return
            cursor: Cursor for pagination
            issue_filter: Custom filter object (overrides other filters)

        Returns:
            List of issues
        """
        # Build filter if not provided
        if issue_filter is None and any(
            [
                team_id,
                state_type,
                priority,
                priority_gte,
                assignee_id is not None,
                has_due_date is not None,
                labels,
                project_id,
            ],
        ):
            builder = IssueFilterBuilder()

            if team_id:
                builder.team(team_id)
            if state_type:
                builder.state_type(state_type)
            if priority is not None:
                builder.priority(priority)
            if priority_gte is not None:
                builder.priority_gte(priority_gte)
            if assignee_id is not None:
                if assignee_id:
                    builder.assignee(assignee_id)
                else:
                    builder.assignee(None)  # Unassigned
            if has_due_date is not None:
                builder.has_due_date(has_due_date)
            if labels:
                builder.labels(labels)
            if project_id:
                builder.project(project_id)

            issue_filter = builder.build()

        # Build variables
        variables = {"first": limit}
        if cursor:
            variables["after"] = cursor
        if issue_filter:
            variables["filter"] = issue_filter

        response = self._execute_query(issue_queries.ISSUES_QUERY, variables)
        issues_data = response["issues"]["nodes"]

        # Process each issue to handle nested structures
        processed_issues = []
        for data in issues_data:
            # Extract labels from nodes structure
            if "labels" in data and isinstance(data["labels"], dict) and "nodes" in data["labels"]:
                data["labels"] = data["labels"]["nodes"]

            processed_issues.append(Issue(**data))

        return processed_issues

    def search_issues(
        self,
        query: str,
        team_id: str | None = None,
        state_type: str | None = None,
        limit: int = 50,
        cursor: str | None = None,
    ) -> list[Issue]:
        """Search for issues by text.

        Args:
            query: Search query string
            team_id: Filter by team ID
            state_type: Filter by state type
            limit: Maximum number of results
            cursor: Cursor for pagination

        Returns:
            List of matching issues
        """
        # Build filter
        builder = IssueFilterBuilder()
        builder.search_query(query)

        if team_id:
            builder.team(team_id)
        if state_type:
            builder.state_type(state_type)

        return self.list_issues(
            limit=limit,
            cursor=cursor,
            issue_filter=builder.build(),
        )

    def create_issue(
        self,
        title: str,
        team_id: str,
        description: str | None = None,
        priority: int | None = None,
        assignee_id: str | None = None,
        labels: list[str] | None = None,
        project_id: str | None = None,
        parent_id: str | None = None,
        due_date: str | None = None,
        estimate: float | None = None,
    ) -> Issue:
        """Create a new issue.

        Args:
            title: Issue title
            team_id: Team ID
            description: Issue description (markdown)
            priority: Priority (0-4)
            assignee_id: Assignee user ID
            labels: List of label IDs or names
            project_id: Project ID
            parent_id: Parent issue ID (for sub-issues)
            due_date: Due date (ISO format)
            estimate: Story point estimate

        Returns:
            The created issue

        Raises:
            ReadOnlyError: If client is in dry-run mode
        """
        # Build input
        input_data = IssueCreateInput(
            title=title,
            teamId=team_id,
            description=description,
            priority=priority,
            assigneeId=assignee_id,
            labelIds=labels or [],
            projectId=project_id,
            parentId=parent_id,
            dueDate=due_date,
            estimate=estimate,
        )

        # Execute mutation
        response = self._execute_mutation(
            issue_queries.CREATE_ISSUE_MUTATION,
            {"input": input_data.model_dump(by_alias=True, exclude_none=True)},
        )

        # Check success
        result = response["issueCreate"]
        if not result["success"]:
            raise LinearAPIError("Failed to create issue")

        return Issue(**result["issue"])

    def update_issue(
        self,
        issue_id: str,
        title: str | None = None,
        description: str | None = None,
        priority: int | None = None,
        assignee_id: str | None = None,
        state_id: str | None = None,
        labels: list[str] | None = None,
        project_id: str | None = None,
        parent_id: str | None = None,
        due_date: str | None = None,
        estimate: float | None = None,
    ) -> Issue:
        """Update an existing issue.

        Args:
            issue_id: Issue ID or identifier
            title: New title
            description: New description
            priority: New priority (0-4)
            assignee_id: New assignee ID
            state_id: New workflow state ID
            labels: New label IDs/names (replaces existing)
            project_id: New project ID
            parent_id: New parent issue ID
            due_date: New due date (ISO format)
            estimate: New estimate

        Returns:
            The updated issue

        Raises:
            ReadOnlyError: If client is in dry-run mode
        """
        # Build input (only include provided fields)
        update_data = {}

        if title is not None:
            update_data["title"] = title
        if description is not None:
            update_data["description"] = description
        if priority is not None:
            update_data["priority"] = priority
        if assignee_id is not None:
            update_data["assigneeId"] = assignee_id
        if state_id is not None:
            update_data["stateId"] = state_id
        if labels is not None:
            update_data["labelIds"] = labels
        if project_id is not None:
            update_data["projectId"] = project_id
        if parent_id is not None:
            update_data["parentId"] = parent_id
        if due_date is not None:
            update_data["dueDate"] = due_date
        if estimate is not None:
            update_data["estimate"] = estimate

        # Execute mutation
        response = self._execute_mutation(
            issue_queries.UPDATE_ISSUE_MUTATION,
            {
                "id": issue_id,
                "input": update_data,
            },
        )

        # Check success
        result = response["issueUpdate"]
        if not result["success"]:
            raise LinearAPIError("Failed to update issue")

        return Issue(**result["issue"])

    def add_comment(
        self,
        issue_id: str,
        body: str,
    ) -> dict[str, Any]:
        """Add a comment to an issue.

        Args:
            issue_id: Issue ID or identifier
            body: Comment body (markdown)

        Returns:
            Comment data

        Raises:
            ReadOnlyError: If client is in dry-run mode
        """
        response = self._execute_mutation(
            issue_queries.ADD_COMMENT_MUTATION,
            {
                "issueId": issue_id,
                "body": body,
            },
        )

        result = response["commentCreate"]
        if not result["success"]:
            raise LinearAPIError("Failed to add comment")

        return result["comment"]

    # Project operations
    def list_projects(
        self,
        team_id: str | None = None,
        state: str | None = None,
        states: list[str] | None = None,
        limit: int = 50,
        cursor: str | None = None,
    ) -> list[Project]:
        """List projects with optional filters.

        Args:
            team_id: Filter by team ID
            state: Filter by single state
            states: Filter by multiple states
            limit: Maximum number of projects
            cursor: Cursor for pagination

        Returns:
            List of projects
        """
        variables = {"first": limit}
        if cursor:
            variables["after"] = cursor

        # Build filter
        filter_obj = {}
        if team_id:
            filter_obj["team"] = {"id": {"eq": team_id}}
        if state:
            filter_obj["state"] = {"eq": state}
        elif states:
            filter_obj["state"] = {"in": states}

        if filter_obj:
            variables["filter"] = filter_obj

        response = self._execute_query(project_queries.PROJECTS_QUERY, variables)
        projects_data = response["projects"]["nodes"]

        return [Project(**data) for data in projects_data]

    def get_project(self, project_id: str) -> Project | None:
        """Get a project by ID.

        Args:
            project_id: Project ID

        Returns:
            The project, or None if not found
        """
        response = self._execute_query(
            project_queries.PROJECT_QUERY,
            {"id": project_id},
        )

        if response["project"]:
            return Project(**response["project"])
        return None

    # Iteration helpers
    def iter_issues(self, **kwargs) -> IssueIterator:
        """Iterate over all issues matching filters.

        Yields issues one at a time, automatically handling pagination.

        Args:
            **kwargs: Same arguments as list_issues()

        Yields:
            Issue objects
        """
        return IssueIterator(self, **kwargs)

    def iter_projects(self, **kwargs) -> ProjectIterator:
        """Iterate over all projects matching filters.

        Yields projects one at a time, automatically handling pagination.

        Args:
            **kwargs: Same arguments as list_projects()

        Yields:
            Project objects
        """
        return ProjectIterator(self, **kwargs)

    # Workflow convenience methods
    def get_workflow_state(self, workflow_state_id: str):
        """Get a workflow state by ID."""
        return self.workflows.get(workflow_state_id)

    def list_workflow_states(self, **kwargs):
        """List workflow states."""
        return self.workflows.list(**kwargs)

    def get_team_workflow(self, team_id: str):
        """Get workflow states for a team."""
        return self.workflows.get_team_workflow(team_id)

    # Milestone convenience methods
    def get_milestone(self, milestone_id: str):
        """Get a milestone by ID."""
        return self.milestones.get(milestone_id)

    def list_project_milestones(self, project_id: str, **kwargs):
        """List milestones for a project."""
        return self.milestones.list_by_project(project_id, **kwargs)

    def create_milestone(self, **kwargs):
        """Create a new milestone."""
        return self.milestones.create(**kwargs)

    # Comment convenience methods
    def get_comment(self, comment_id: str):
        """Get a comment by ID."""
        return self.comments.get(comment_id)

    def list_issue_comments(self, issue_id: str, **kwargs):
        """List comments for an issue."""
        return self.comments.list_issue_comments(issue_id, **kwargs)

    def create_comment(self, issue_id: str, body: str, **kwargs):
        """Create a comment on an issue."""
        return self.comments.create(issue_id, body, **kwargs)


class IssueIterator:
    """Iterator for paginating through issues."""

    def __init__(self, client: LinearClient, **kwargs):
        """Initialize the iterator."""
        self.client = client
        self.kwargs = kwargs
        self.cursor = None
        self.current_page = []
        self.has_next = True
        self.page_index = 0

    def __iter__(self):
        """Return iterator instance."""
        return self

    def __next__(self) -> Issue:
        """Get next issue."""
        # If we have items in current page, return next one
        if self.page_index < len(self.current_page):
            item = self.current_page[self.page_index]
            self.page_index += 1
            return item

        # If no more pages, stop
        if not self.has_next:
            raise StopIteration

        # Fetch next page
        self.kwargs["cursor"] = self.cursor
        result = self.client._execute_query(
            issue_queries.ISSUES_QUERY,
            self._build_variables(),
        )

        # Extract data
        data = result["issues"]
        self.current_page = [Issue(**item) for item in data["nodes"]]
        self.has_next = data["pageInfo"]["hasNextPage"]
        self.cursor = data["pageInfo"]["endCursor"]
        self.page_index = 0

        # Return first item from new page
        if self.current_page:
            self.page_index = 1
            return self.current_page[0]
        raise StopIteration

    def _build_variables(self) -> dict[str, Any]:
        """Build query variables from kwargs."""
        # Extract standard parameters
        limit = self.kwargs.get("limit", 50)
        variables = {"first": min(limit, 100)}  # Cap at 100 per page

        if self.cursor:
            variables["after"] = self.cursor

        # Handle filter
        if "filter" in self.kwargs:
            variables["filter"] = self.kwargs["filter"]
        else:
            # Build filter from other kwargs
            # (Similar logic to list_issues)
            pass

        return variables


class ProjectIterator:
    """Iterator for paginating through projects."""

    def __init__(self, client: LinearClient, **kwargs):
        """Initialize the iterator."""
        self.client = client
        self.kwargs = kwargs
        self.cursor = None
        self.current_page = []
        self.has_next = True
        self.page_index = 0

    def __iter__(self):
        """Return iterator instance."""
        return self

    def __next__(self) -> Project:
        """Get next project."""
        # Similar implementation to IssueIterator
        if self.page_index < len(self.current_page):
            item = self.current_page[self.page_index]
            self.page_index += 1
            return item

        if not self.has_next:
            raise StopIteration

        # Fetch next page
        self.kwargs["cursor"] = self.cursor

        # Build variables
        variables = {"first": self.kwargs.get("limit", 50)}
        if self.cursor:
            variables["after"] = self.cursor

        # Add filters
        filter_obj = {}
        if "team_id" in self.kwargs:
            filter_obj["team"] = {"id": {"eq": self.kwargs["team_id"]}}
        if "state" in self.kwargs:
            filter_obj["state"] = {"eq": self.kwargs["state"]}
        elif "states" in self.kwargs:
            filter_obj["state"] = {"in": self.kwargs["states"]}

        if filter_obj:
            variables["filter"] = filter_obj

        result = self.client._execute_query(project_queries.PROJECTS_QUERY, variables)

        # Extract data
        data = result["projects"]
        self.current_page = [Project(**item) for item in data["nodes"]]
        self.has_next = data["pageInfo"]["hasNextPage"]
        self.cursor = data["pageInfo"]["endCursor"]
        self.page_index = 0

        # Return first item from new page
        if self.current_page:
            self.page_index = 1
            return self.current_page[0]
        raise StopIteration
