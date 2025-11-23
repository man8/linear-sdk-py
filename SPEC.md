# Linear SDK for Python Specification

## Overview

Linear SDK for Python is a general-purpose Python GraphQL client for the Linear API that provides a clean, type-safe interface for interacting with Linear's issue tracking system. The client supports both read and write operations with built-in safety features including dry-run mode for testing and comprehensive rate limiting.

## Core Requirements

### Authentication and Configuration

- **Token-based authentication**: Accept API token as constructor parameter
- **Dry-run mode**: Optional testing mode that blocks all mutations regardless of token permissions
- **Configuration immutability**: Settings cannot be changed after instantiation

### GraphQL Operations

#### Read Operations

- **Issues**
  - Get issue details, children, relationships, assignees, labels
  - Support issues that optionally belong to projects
  - Support optional milestone associations within projects

- **Projects**
  - Get project details and associated issues
  - List projects by team or workspace

- **Users**
  - Get user information for assignees/reporters
  - List users in workspace/team

- **Labels**
  - Get label information for issues
  - List available labels

- **Teams**
  - Get team information and team cycles
  - List teams in workspace

- **Milestones**
  - Get project milestone information and associated issues
  - List milestones within projects

- **Cycles**
  - Get team cycle information
  - List cycles (current, previous, next, all)

- **Relationships**
  - Get issue relationships (blocks, depends_on, relates_to, etc.)
  - Support bidirectional relationship queries

#### Write Operations (blocked in dry-run mode)

- **Issue management**
  - Create new issues with full attribute support
  - Update existing issues including project/milestone assignments
  - Archive/unarchive issues

- **Project management**
  - Create and update projects
  - Manage project milestones

- **Label management**
  - Create labels
  - Assign/unassign labels to issues

- **Relationship management**
  - Create issue relationships
  - Update/remove existing relationships

### Technical Features

#### Rate Limiting
- Use easylimit library (git+https://github.com/man8/easylimit.git)
- Respect Linear API rate limits
- Implement exponential backoff for 429/5xx responses

#### Pagination
- Support cursor-based pagination for large result sets
- Provide automatic pagination with configurable page sizes
- Return iterators for efficient memory usage

#### Error Handling
- Comprehensive error types for different failure scenarios
- Clear error messages for debugging
- Proper handling of network failures and API errors

#### Type Safety
- Full Pydantic models for all Linear entities
- Type hints throughout the codebase
- Runtime validation of API responses

## API Design

### Client Initialization

```python
from linear_sdk import LinearClient

# Normal client (respects token permissions)
client = LinearClient(token="your_token")

# Dry-run client (blocks all mutations for testing)
test_client = LinearClient(token="your_token", dry_run=True)
```

### Issue Operations

```python
# Get single issue
issue = client.get_issue("EX-1234")  # Returns Issue Pydantic model

# Get issues with filters
issues = client.get_issues(
    team_id="team_123",
    state=["In Progress", "Todo"],
    assignee_id="user_456"
)

# Get issue with related data
issue = client.get_issue(
    "EX-1234",
    include_project=True,
    include_milestone=True,
    include_relationships=True
)

# Create issue (read-write mode only)
new_issue = client.create_issue(
    title="Bug in payment processing",
    description="Payment fails when...",
    team_id="team_123",
    project_id="proj_456",  # Optional
    milestone_id="mile_789",  # Optional
    assignee_id="user_123",
    labels=["bug", "payment"]
)

# Update issue (read-write mode only)
updated = client.update_issue(
    "EX-1234",
    state="In Progress",
    assignee_id="user_789"
)
```

### Project Operations

```python
# Get project by identifier
project = client.get_project("backend-refactor")

# List projects
projects = client.get_projects(team_id="team_123")

# Get project with milestones
project = client.get_project(
    "backend-refactor",
    include_milestones=True
)

# Get issues in project
issues = client.get_project_issues("proj_123")
```

### Milestone Operations

```python
# Get milestone
milestone = client.get_milestone("mile_123")

# Get issues in milestone
issues = client.get_milestone_issues("mile_123")

# List project milestones
milestones = client.get_project_milestones("proj_123")
```

### Team and Cycle Operations

```python
# Get team
team = client.get_team("team_123")

# Get team cycles
cycles = client.get_team_cycles(
    team_id="team_123",
    type="current"  # current, previous, next, or all
)

# Get cycle issues
issues = client.get_cycle_issues("cycle_123")
```

### Relationship Operations

```python
# Get issue relationships
relationships = client.get_issue_relationships("EX-1234")

# Create relationship (read-write mode only)
client.create_relationship(
    issue_id="EX-1234",
    related_issue_id="EX-5678",
    type="blocks"
)
```

### Custom GraphQL Queries

```python
# Execute custom query
query = """
    query($id: String!) {
        issue(id: $id) {
            title
            customField
        }
    }
"""
result = client.execute_query(query, variables={"id": "issue_123"})

# Execute custom mutation (read-write mode only)
mutation = """
    mutation($input: IssueUpdateInput!) {
        issueUpdate(input: $input) {
            issue {
                id
                title
            }
        }
    }
"""
result = client.execute_mutation(
    mutation,
    variables={"input": {"id": "issue_123", "title": "New Title"}}
)
```

## Data Models

All entities are represented as Pydantic models with full type safety:

```python
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

class Issue(BaseModel):
    id: str
    identifier: str  # e.g., "EX-1234"
    title: str
    description: Optional[str]
    state: str
    priority: Optional[int]
    estimate: Optional[int]
    created_at: datetime
    updated_at: datetime
    due_date: Optional[datetime]

    # Relationships
    assignee: Optional[User]
    project: Optional[Project]
    milestone: Optional[Milestone]
    team: Team
    labels: List[Label]
    parent: Optional[Issue]
    children: List[Issue]

class Project(BaseModel):
    id: str
    name: str
    description: Optional[str]
    state: str
    start_date: Optional[datetime]
    target_date: Optional[datetime]

    # Relationships
    team: Team
    milestones: List[Milestone]
    lead: Optional[User]

# ... other models (User, Team, Label, Milestone, Cycle, etc.)
```

## Safety Features

### Dry-Run Mode for Testing

```python
# Dry-run client for testing
client = LinearClient(token="token", dry_run=True)

# These operations work
issues = client.get_issues()
project = client.get_project("backend-refactor")

# These operations raise ReadOnlyError (even with write token)
try:
    client.create_issue(...)  # Raises ReadOnlyError
    client.update_issue(...)  # Raises ReadOnlyError
    client.execute_mutation(...)  # Raises ReadOnlyError
except ReadOnlyError as e:
    print(f"Mutation blocked in dry-run: {e}")
```

### Token Security
- Tokens are never logged or included in error messages
- Tokens are stored securely within the client instance
- No token exposure in debug output or stack traces

### Validation
- All operations are validated before execution
- Input data is validated using Pydantic models
- API responses are validated against expected schemas

## Error Handling

```python
from linear_sdk.exceptions import (
    LinearAPIError,      # Base exception
    AuthenticationError, # Invalid token
    RateLimitError,     # Rate limit exceeded
    NotFoundError,      # Resource not found
    ValidationError,    # Invalid input data
    ReadOnlyError,      # Mutation blocked in dry-run mode
    NetworkError        # Network connectivity issues
)

try:
    issue = client.get_issue("EX-9999")
except NotFoundError:
    print("Issue not found")
except RateLimitError as e:
    print(f"Rate limit hit, retry after {e.retry_after} seconds")
except LinearAPIError as e:
    print(f"API error: {e}")
```

## Testing Strategy

### Test-Driven Development
- Write tests before implementation
- Use pytest as the testing framework
- Aim for >90% code coverage

### Integration Testing
- Use pytest-recorder to record real API responses
- Anonymize recorded cassettes for security
- Test all major API operations

### Unit Testing
- Mock external dependencies
- Test individual components in isolation
- Focus on edge cases and error conditions

### Test Structure
```
tests/
├── unit/
│   ├── test_client.py
│   ├── test_models.py
│   ├── test_queries.py
│   └── test_rate_limiting.py
├── integration/
│   ├── test_issues.py
│   ├── test_projects.py
│   ├── test_relationships.py
│   └── test_pagination.py
└── cassettes/          # Anonymized HTTP recordings
    └── *.yaml
```

## Performance Considerations

### Efficient Pagination
- Use cursor-based pagination
- Provide iterator interfaces for large datasets
- Configurable page sizes

### Caching
- Optional response caching for read operations
- Cache invalidation on write operations
- Configurable cache TTL

### Connection Pooling
- Reuse HTTP connections
- Configurable connection pool size
- Proper connection cleanup

## Dependencies

- **Python**: >=3.9
- **uv**: For dependency management
- **gql**: GraphQL client foundation
- **pydantic**: Data validation and models
- **easylimit**: Rate limiting (git+https://github.com/man8/easylimit.git)
- **httpx**: Async HTTP client
- **pytest**: Testing framework
- **pytest-recorder**: HTTP cassette recording
- **pytest-asyncio**: Async test support

## Future Enhancements

### Phase 1 (Current)
- Core read/write operations
- Basic entity support
- Rate limiting and error handling

### Phase 2
- Webhook support
- Real-time subscriptions
- Advanced filtering and search

### Phase 3
- CLI tool for common operations
- Integration with popular frameworks
- Performance optimizations

## Success Criteria

- [ ] Successfully authenticate with Linear API using token
- [ ] Retrieve all major entity types with Pydantic models
- [ ] Support issue-project-milestone relationships correctly
- [ ] Handle pagination correctly for large datasets
- [ ] Respect rate limits and implement proper backoff
- [ ] Support optional dry-run mode for testing
- [ ] TDD test suite with pytest and anonymized cassettes
- [ ] Clean, reusable API suitable for multiple projects
- [ ] Proper mutation blocking in dry-run mode
- [ ] Full type safety with Pydantic models
- [ ] Comprehensive documentation and examples
- [ ] Published to PyPI for easy installation
