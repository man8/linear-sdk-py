# Contributing to Linear SDK for Python

Thank you for your interest in contributing to Linear SDK for Python! This guide will help you get started.

## Development Setup

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/yourusername/pylinear.git
   cd pylinear
   ```

2. **Create a virtual environment with uv**
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   uv pip install -e ".[dev]"
   ```

## Development Workflow

### 1. Create a feature branch
```bash
git checkout -b feature/your-feature-name
```

### 2. Make your changes
- Write tests first (TDD approach)
- Implement your feature
- Update documentation as needed

### 3. Run tests
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit/test_client.py

# Run with coverage
pytest --cov=pylinear
```

### 4. Check code quality
```bash
# Format code
black .
isort .

# Run linters
ruff check .
mypy pylinear
```

### 5. Commit your changes
```bash
git add .
git commit -m "feat: add new feature"
```

Follow [Conventional Commits](https://www.conventionalcommits.org/) for commit messages:
- `feat:` for new features
- `fix:` for bug fixes
- `docs:` for documentation changes
- `test:` for test additions/changes
- `refactor:` for code refactoring
- `chore:` for maintenance tasks

### 6. Push and create PR
```bash
git push origin feature/your-feature-name
```

Then create a pull request on GitHub.

## Testing

### Unit Tests
Located in `tests/unit/`, these tests mock all external dependencies:
```bash
pytest tests/unit/
```

### Integration Tests
Located in `tests/integration/`, these tests use recorded API responses:
```bash
pytest tests/integration/
```

### Recording New Cassettes
To record new API responses for integration tests:
```bash
LINEAR_API_TOKEN=your_token pytest tests/integration/test_file.py --record-mode=once
```

**Important**: Always anonymize cassettes before committing!

## Code Style

- Use [Black](https://black.readthedocs.io/) for formatting
- Use [isort](https://pycqa.github.io/isort/) for import sorting
- Use [Ruff](https://beta.ruff.rs/) for linting
- Use [mypy](http://mypy-lang.org/) for type checking
- Follow PEP 8 guidelines
- Use type hints for all function signatures
- Write docstrings for all public functions/classes

## Documentation

- Update docstrings for any API changes
- Update README.md for new features
- Add examples for new functionality
- Keep CHANGELOG.md up to date

## Pull Request Guidelines

1. **Tests**: All tests must pass
2. **Coverage**: Maintain or improve code coverage
3. **Documentation**: Update relevant documentation
4. **Type Safety**: No mypy errors
5. **Code Quality**: No linting errors
6. **Commits**: Clean, logical commit history

## Getting Help

- Open an issue for bugs or feature requests
- Join discussions in existing issues
- Ask questions in pull requests

## Security

- Never commit API tokens or sensitive data
- Always anonymize test cassettes
- Report security issues privately

Thank you for contributing!
