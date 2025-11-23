# Linear SDK for Python

A modern, type-safe Python client for the Linear API with built-in rate limiting and comprehensive GraphQL support.

## Features

- 🚀 **Full GraphQL Support** - Complete read/write operations for Linear entities
- 🔒 **Dry-Run Mode** - Test scripts safely without making changes
- 🔄 **Smart Rate Limiting** - Built-in rate limiting with exponential backoff
- 📦 **Type Safety** - Full Pydantic models with type hints
- 🔍 **Comprehensive Coverage** - Issues, Projects, Milestones, Teams, Cycles, and more
- 🧪 **Well Tested** - TDD approach with recorded integration tests
- ⚡ **Async Support** - Both sync and async operations supported

## Why Another Linear Client?

While several Python Linear clients exist ([linear-api](https://github.com/MotleyAI/linear-api), [linear-py](https://pypi.org/project/linear-py/), [linear-python](https://pypi.org/project/linear-python/)), this library was built to address specific requirements:

- **Comprehensive API coverage** - Full support for relationships, milestones, comments, cycles, workflows, and initiatives (not just issues and projects)
- **Production-ready testing** - Test-driven development with pytest-recorder cassettes for reliable offline testing
- **Built-in rate limiting** - Integrated rate limiting with exponential backoff using easylimit
- **Dry-run mode** - Immutable testing mode for safely validating scripts without making changes
- **Type safety** - Pydantic v2 models throughout with full type hints and validation

Existing alternatives offer basic functionality but lack comprehensive entity coverage. For example, as of this writing, [linear-api](https://github.com/MotleyAI/linear-api) supports only four core managers (issues, projects, teams, users) and doesn't yet support creating comments ([PR still open](https://github.com/MotleyAI/linear-api/pull/10)).

## Installation

### From PyPI (Coming Soon)

```bash
pip install linear-sdk-py
```

### From Source

```bash
# Clone the repository
git clone https://github.com/man8/linear-sdk-py.git
cd linear-sdk-py

# Install with uv (recommended)
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -e .

# Or install with pip
pip install -e .
```

## Quick Start

```python
from linear_sdk import LinearClient

# Initialize client
client = LinearClient(token="your_linear_api_token")

# Get an issue
issue = client.get_issue("EX-1234")
print(f"{issue.identifier}: {issue.title}")

# List issues with filters
issues = client.get_issues(
    team_id="team_123",
    state=["In Progress", "Todo"],
    limit=10
)

for issue in issues:
    print(f"- {issue.identifier}: {issue.title} ({issue.state})")

# Create an issue (requires a write-enabled token)
client = LinearClient(token="your_token")
new_issue = client.create_issue(
    title="Fix payment processing bug",
    description="Payments fail when user has multiple cards",
    team_id="team_123",
    labels=["bug", "payment"]
)
```

## Dry-Run Mode

For testing scripts without making changes, you can use dry-run mode:

```python
# This client blocks all mutations, regardless of token permissions
test_client = LinearClient(token="your_token", dry_run=True)

# Read operations work normally
issues = test_client.get_issues()

# Write operations raise ReadOnlyError
try:
    test_client.create_issue(...)  # Raises ReadOnlyError
except ReadOnlyError:
    print("Mutations blocked in dry-run mode")
```

## Core Operations

### Issues

```python
# Get issue with related data
issue = client.get_issue(
    "EX-1234",
    include_project=True,
    include_milestone=True,
    include_relationships=True
)

# Search issues
issues = client.search_issues(
    query="payment bug",
    team_id="team_123"
)

# Get child issues
children = client.get_issue_children("EX-1234")

# Update issue (read-write mode)
updated = client.update_issue(
    "EX-1234",
    state="In Progress",
    assignee_id="user_123"
)
```

### Projects

```python
# Get project
project = client.get_project("backend-refactor")

# List team projects
projects = client.get_projects(team_id="team_123")

# Get project issues
issues = client.get_project_issues(
    "proj_123",
    include_archived=False
)

# Get project milestones
milestones = client.get_project_milestones("proj_123")
```

### Teams and Cycles

```python
# List teams
teams = client.get_teams()

# Get current cycle
current_cycle = client.get_team_cycles(
    team_id="team_123",
    type="current"
)[0]

# Get cycle issues
issues = client.get_cycle_issues(current_cycle.id)
```

### Custom GraphQL Queries

For operations not covered by convenience methods:

```python
# Custom query
query = """
    query($teamId: ID!) {
        team(id: $teamId) {
            name
            velocity
            issues {
                nodes {
                    identifier
                    title
                }
            }
        }
    }
"""

result = client.execute_query(
    query,
    variables={"teamId": "team_123"}
)
```

## Error Handling

The library provides specific exceptions for different error scenarios:

```python
from linear_sdk.exceptions import (
    LinearAPIError,
    AuthenticationError,
    RateLimitError,
    NotFoundError,
    ValidationError,
    ReadOnlyError
)

try:
    issue = client.get_issue("INVALID-ID")
except NotFoundError:
    print("Issue not found")
except RateLimitError as e:
    print(f"Rate limited. Retry after {e.retry_after} seconds")
except AuthenticationError:
    print("Invalid API token")
except LinearAPIError as e:
    print(f"API error: {e}")
```

## Pagination

The library handles pagination automatically:

```python
# Get all issues (automatically paginated)
all_issues = client.get_issues(team_id="team_123")

# Manual pagination control
page1 = client.get_issues(team_id="team_123", limit=50)
page2 = client.get_issues(
    team_id="team_123",
    limit=50,
    cursor=page1.next_cursor
)

# Iterate efficiently over large datasets
for issue in client.iter_issues(team_id="team_123"):
    process_issue(issue)
```

## Development

### Setup Development Environment

```bash
# Clone repository
git clone https://github.com/man8/linear-sdk-py.git
cd linear-sdk-py

# Create virtual environment with uv
uv venv
source .venv/bin/activate

# Install dependencies
uv pip install -e ".[dev]"

# Run tests
pytest

# Run tests with coverage
pytest --cov=linear_sdk --cov-report=html

# Run linters
ruff check .
mypy linear_sdk
```

### Project Structure

```
linear-sdk-py/
├── src/
│   └── linear_sdk/
│       ├── __init__.py          # Package exports
│       ├── client.py            # Main LinearClient class
│       ├── models/              # Pydantic models
│       │   ├── __init__.py
│       │   ├── issue.py
│       │   ├── project.py
│       │   ├── user.py
│       │   └── ...
│       ├── operations/          # GraphQL operations
│       │   ├── __init__.py
│       │   ├── issues.py
│       │   ├── projects.py
│       │   └── ...
│       ├── queries/             # GraphQL query builders
│       │   ├── __init__.py
│       │   └── builders.py
│       ├── exceptions.py        # Custom exceptions
│       ├── rate_limiter.py      # Rate limiting logic
│       └── types.py             # Type definitions
├── tests/
│   ├── unit/                    # Unit tests
│   ├── integration/             # Integration tests
│   └── cassettes/               # Recorded HTTP responses
├── pyproject.toml               # Project configuration
├── README.md                    # This file
├── SPEC.md                      # Detailed specification
├── CONTRIBUTING.md              # Contribution guidelines
└── LICENSE                      # MIT License
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit/test_client.py

# Run with verbose output
pytest -v

# Run only unit tests
pytest tests/unit/

# Run only integration tests
pytest tests/integration/

# Record new cassettes (requires valid API token)
LINEAR_API_TOKEN=your_token pytest tests/integration/ --record-mode=once
```

### Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Write tests for your changes
4. Implement your changes
5. Ensure all tests pass (`pytest`)
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

Please ensure:
- All tests pass
- Code follows the project style (run `ruff` and `mypy`)
- New features include tests
- Documentation is updated as needed

## API Token

To use the Linear SDK, you need a Linear API token:

1. Go to Linear Settings → API → Personal API Keys
2. Create a new key with appropriate scopes
3. Use the token when initializing the client

**Note**: Linear supports read-only Personal API Keys. When creating a key, you can select "Read" permissions for safe read-only access. This library also offers a dry-run mode for testing scenarios where you want to ensure no mutations regardless of token permissions.

For security:
- Never commit tokens to version control
- Use environment variables for tokens
- Consider using a secrets manager in production
- Use Linear's read-only tokens when you only need to read data

## License

MIT License - see LICENSE file for details.

## Acknowledgments

- Built on the excellent [gql](https://github.com/graphql-python/gql) GraphQL client
- Rate limiting powered by [easylimit](https://github.com/man8/easylimit)
- Inspired by Linear's official SDKs

## Roadmap

- [x] Core read operations
- [x] Write operations with safety features
- [x] Comprehensive error handling
- [x] Rate limiting
- [ ] Webhook support
- [ ] Real-time subscriptions
- [ ] CLI tool
- [ ] Advanced caching
- [ ] Published to PyPI

## Support

- [Documentation](https://linear-sdk-py.readthedocs.io) (Coming Soon)
- [Issue Tracker](https://github.com/man8/linear-sdk-py/issues)
- [Linear API Docs](https://linear.app/developers/graphql)
