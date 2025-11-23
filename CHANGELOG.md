# Changelog

All notable changes to Linear SDK for Python will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project structure and setup
- Core `LinearClient` class with read-only mode support
- Pydantic models for all Linear entities (Issue, Project, User, Team, etc.)
- GraphQL query builders and fragments
- Rate limiting with easylimit library
- Comprehensive error handling with custom exceptions
- Basic authentication support
- Project skeleton with proper module organization
- Unit test framework with pytest
- Integration test setup with pytest-recorder
- Type hints throughout the codebase
- Development tooling (Black, Ruff, mypy)

### Changed
- N/A

### Deprecated
- N/A

### Removed
- N/A

### Fixed
- N/A

### Security
- Token handling ensures credentials are never logged
- Read-only mode prevents accidental mutations

## [0.1.0] - TBD

Initial release of Linear SDK for Python.

[Unreleased]: https://github.com/man8/pylinear/compare/v0.1.0...HEAD
