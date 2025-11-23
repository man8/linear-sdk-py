# Linear SDK for Python Project Structure

## Directory Layout

```
pylinear/
├── src/
│   └── pylinear/
│       ├── __init__.py              # Package exports and version
│       ├── client.py                # Main LinearClient class
│       ├── config.py                # Configuration and settings
│       ├── constants.py             # API constants and enums
│       ├── exceptions.py            # Custom exception classes
│       ├── rate_limiter.py          # Rate limiting implementation
│       ├── types.py                 # Type aliases and protocols
│       ├── utils.py                 # Utility functions
│       │
│       ├── models/                  # Pydantic data models
│       │   ├── __init__.py
│       │   ├── base.py              # Base model classes
│       │   ├── issue.py             # Issue-related models
│       │   ├── project.py           # Project and milestone models
│       │   ├── user.py              # User and team models
│       │   ├── cycle.py             # Cycle models
│       │   ├── label.py             # Label models
│       │   ├── relationship.py      # Issue relationship models
│       │   └── workflow.py          # Workflow state models
│       │
│       ├── operations/              # High-level API operations
│       │   ├── __init__.py
│       │   ├── base.py              # Base operation class
│       │   ├── issues.py            # Issue operations
│       │   ├── projects.py          # Project operations
│       │   ├── users.py             # User operations
│       │   ├── teams.py             # Team operations
│       │   ├── cycles.py            # Cycle operations
│       │   ├── labels.py            # Label operations
│       │   └── relationships.py     # Relationship operations
│       │
│       ├── queries/                 # GraphQL query builders
│       │   ├── __init__.py
│       │   ├── fragments.py         # Reusable GraphQL fragments
│       │   ├── issue_queries.py     # Issue-specific queries
│       │   ├── project_queries.py   # Project-specific queries
│       │   ├── user_queries.py      # User-specific queries
│       │   └── builders.py          # Query builder utilities
│       │
│       └── transport/               # HTTP and GraphQL transport
│           ├── __init__.py
│           ├── client.py            # GraphQL client wrapper
│           └── auth.py              # Authentication handling
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                  # Pytest configuration and fixtures
│   │
│   ├── unit/                        # Unit tests (mocked)
│   │   ├── __init__.py
│   │   ├── test_client.py           # Client initialization tests
│   │   ├── test_models.py           # Model validation tests
│   │   ├── test_rate_limiter.py     # Rate limiting tests
│   │   ├── test_query_builders.py   # Query builder tests
│   │   └── test_exceptions.py       # Exception handling tests
│   │
│   ├── integration/                 # Integration tests (with cassettes)
│   │   ├── __init__.py
│   │   ├── test_auth.py             # Authentication tests
│   │   ├── test_issues.py           # Issue operation tests
│   │   ├── test_projects.py         # Project operation tests
│   │   ├── test_teams.py            # Team operation tests
│   │   ├── test_pagination.py       # Pagination tests
│   │   ├── test_relationships.py    # Relationship tests
│   │   └── test_error_handling.py   # Error scenario tests
│   │
│   └── cassettes/                   # Recorded HTTP responses
│       └── *.yaml                   # Anonymized API recordings
│
├── docs/                            # Documentation
│   ├── api/                         # API reference
│   ├── examples/                    # Example scripts
│   └── guides/                      # User guides
│
├── examples/                        # Standalone examples
│   ├── basic_usage.py
│   ├── issue_management.py
│   ├── project_tracking.py
│   └── custom_queries.py
│
├── pyproject.toml                   # Project configuration
├── README.md                        # Project overview
├── SPEC.md                          # Detailed specification
├── PROJECT_STRUCTURE.md             # This file
├── CONTRIBUTING.md                  # Contribution guidelines
├── CHANGELOG.md                     # Version history
├── LICENSE                          # MIT license
└── .gitignore                       # Git ignore rules
```

## Module Descriptions

### Core Modules

#### `client.py`
The main entry point containing the `LinearClient` class. Orchestrates all operations and manages configuration.

```python
class LinearClient:
    def __init__(self, token: str, read_only: bool = False, ...): ...
    def get_issue(self, identifier: str, **options) -> Issue: ...
    def create_issue(self, **data) -> Issue: ...
    # ... other operations
```

#### `models/`
Pydantic models representing Linear entities. Each model includes:
- Field definitions with proper types
- Validation rules
- Serialization/deserialization logic
- Relationship handling

#### `operations/`
High-level operation classes that encapsulate business logic:
- Input validation
- Query construction
- Response parsing
- Error handling

#### `queries/`
GraphQL query construction:
- Query fragments for reusability
- Dynamic query building
- Variable handling
- Response mapping

#### `transport/`
Low-level communication:
- GraphQL client setup
- HTTP connection management
- Authentication injection
- Response handling

### Key Design Patterns

#### 1. Separation of Concerns
- Models: Data representation
- Operations: Business logic
- Queries: GraphQL construction
- Transport: Network communication

#### 2. Dependency Injection
- Client accepts configuration
- Operations receive client instance
- Testable components

#### 3. Factory Pattern
- Query builders create queries
- Model factories for testing
- Configuration builders

#### 4. Strategy Pattern
- Different pagination strategies
- Configurable retry policies
- Pluggable rate limiters

### Data Flow

1. **User Request** → `LinearClient` method
2. **Operation Layer** → Validates input, determines query
3. **Query Builder** → Constructs GraphQL query
4. **Transport Layer** → Executes request with auth
5. **Rate Limiter** → Ensures rate limits
6. **Response** → Parsed into Pydantic models
7. **Return** → Type-safe response to user

### Testing Structure

#### Unit Tests
- Mock all external dependencies
- Test individual components
- Focus on logic and edge cases
- Fast execution

#### Integration Tests
- Use pytest-recorder for cassettes
- Test full request/response cycle
- Anonymize sensitive data
- Validate against real API

### Configuration

#### Environment Variables
- `LINEAR_API_TOKEN`: API authentication
- `LINEAR_API_URL`: API endpoint (optional)
- `LINEAR_RATE_LIMIT`: Custom rate limit

#### Client Configuration
```python
client = LinearClient(
    token="...",
    read_only=False,
    timeout=30,
    max_retries=3,
    page_size=50,
    cache_ttl=300
)
```

### Extension Points

#### Custom Operations
Users can extend functionality:
```python
from pylinear.operations import BaseOperation

class CustomOperation(BaseOperation):
    def execute(self, **kwargs):
        # Custom implementation
        pass
```

#### Custom Models
Extend models for additional fields:
```python
from pylinear.models import Issue

class ExtendedIssue(Issue):
    custom_field: str
    extra_data: dict
```

#### Plugin System
Future support for plugins:
- Custom authentication
- Additional rate limiters
- Cache backends
- Logging adapters

### Security Considerations

1. **Token Handling**
   - Never log tokens
   - Secure storage in memory
   - Clear on deletion

2. **Input Validation**
   - Pydantic validation
   - SQL injection prevention
   - GraphQL query sanitization

3. **Network Security**
   - HTTPS only
   - Certificate validation
   - Timeout handling

### Performance Optimization

1. **Query Efficiency**
   - Request only needed fields
   - Batch operations when possible
   - Reuse fragments

2. **Caching Strategy**
   - Optional response caching
   - Cache invalidation
   - Memory management

3. **Connection Pooling**
   - Reuse HTTP connections
   - Configure pool size
   - Proper cleanup

### Error Handling Hierarchy

```
LinearAPIError (base)
├── AuthenticationError
├── AuthorizationError
├── ValidationError
│   ├── InvalidInputError
│   └── MissingFieldError
├── NetworkError
│   ├── TimeoutError
│   └── ConnectionError
├── RateLimitError
├── NotFoundError
└── ReadOnlyError
```

### Logging

Structured logging throughout:
```python
import logging

logger = logging.getLogger("pylinear")

# Usage
logger.debug("Executing query", extra={"query_type": "issue"})
logger.error("API error", extra={"status": 404, "endpoint": "/issue"})
```

### Async Support

Future async implementation:
```python
import asyncio
from pylinear import AsyncLinearClient

async def main():
    async with AsyncLinearClient(token="...") as client:
        issue = await client.get_issue("EX-1234")
        print(issue.title)

asyncio.run(main())
```
