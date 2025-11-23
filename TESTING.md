# Linear SDK for Python Testing Guide

This guide explains how to test the Linear SDK for Python client with your Linear API token.

## Prerequisites

1. A Linear account with API access
2. Python 3.9+ installed
3. uv package manager (or pip)

## Setup

### 1. Create a Read-Only API Token

1. Go to [Linear Settings > API](https://linear.app/settings/api)
2. Click "Create new API key"
3. Give it a descriptive name (e.g., "Linear SDK for Python Testing - Read Only")
4. **Important**: Select "Read" permissions to create a read-only token
5. Copy the generated token (starts with `lin_api_`)

### 2. Configure Your Environment

You have three options for providing your API token:

#### Option A: Environment Variable (Recommended for testing)
```bash
export LINEAR_API_KEY="lin_api_your_token_here"
```

#### Option B: .env File
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your token
LINEAR_API_KEY=lin_api_your_token_here
```

#### Option C: Direct in Code (Not recommended)
```python
client = LinearClient(api_key="lin_api_your_token_here")
```

### 3. Install Dependencies

```bash
# Using uv (recommended)
uv pip install -e ".[test]"

# Or using pip
pip install -e ".[test]"
```

## Running Tests

### 1. Basic Connection Test

First, verify your setup works:

```bash
python test_connection.py
```

This script will:
- Verify your API token is valid
- Display your Linear user information
- List your teams and recent issues
- Test dry-run mode to ensure mutations are blocked

### 2. Comprehensive Read Operations Test

To test all read operations:

```bash
python examples/read_operations_test.py
```

This demonstrates:
- Fetching user/viewer information
- Listing teams, issues, projects, cycles
- Searching issues
- Working with labels and workflow states

### 3. Using the Test Configuration Module

For more advanced testing scenarios:

```python
from test_config import get_test_client

# Get a configured client
client = get_test_client()

# Or override dry_run mode
test_client = get_test_client(dry_run=True)
```

### 4. Running the Test Suite

To run the automated test suite:

```bash
# Run all tests
pytest

# Run only unit tests (no API calls)
pytest -m unit

# Run integration tests (uses cassettes)
pytest -m integration

# Run with coverage
pytest --cov=pylinear
```

## Capturing Test Cassettes

To record new cassettes for the test suite:

1. Ensure your LINEAR_API_KEY is set
2. Temporarily enable cassette recording in tests
3. Run the specific test to record
4. **Important**: Anonymize the cassette data before committing

Example:
```bash
# Record a specific test
pytest tests/integration/test_issues.py::test_list_issues --record-mode=once

# The cassette will be saved in tests/cassettes/
```

## Troubleshooting

### "API key not found" Error
- Ensure LINEAR_API_KEY is set in your environment
- Check that .env file is in the correct location
- Verify the token starts with `lin_api_`

### "Permission denied" Errors
- Ensure you're using a read-only token for testing
- The dry_run mode should prevent all mutations
- Check that you're not trying to perform write operations

### Rate Limiting
- The client includes automatic rate limiting (1200 calls/hour)
- If you hit limits, wait a few minutes and retry
- Adjust rate limits in client initialization if needed

## Safety Features

Linear SDK for Python includes several safety features for testing:

1. **Dry-run Mode**: Blocks all mutations regardless of token permissions
   ```python
   client = LinearClient(api_key=token, dry_run=True)
   ```

2. **Read-only Token Support**: Linear supports native read-only API tokens

3. **Rate Limiting**: Built-in rate limiting prevents API abuse

4. **Type Safety**: Full type hints help catch errors early

## Next Steps

After successful testing:

1. Run the full test suite to ensure everything works
2. Help capture and anonymize test cassettes
3. Report any issues or unexpected behavior
4. Consider contributing examples or improvements

## Security Notes

- **Never commit your API token** to version control
- Always use read-only tokens for testing
- The .env file is gitignored for safety
- Anonymize any captured test data before sharing
