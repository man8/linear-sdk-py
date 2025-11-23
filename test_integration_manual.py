#!/usr/bin/env python3
"""Manual integration test script for PyLinear.

This script can be run with a Linear API key to test the integration
and record cassettes for the pytest-recorder test suite.

Usage:
    LINEAR_API_KEY="your_read_only_key_here" python test_integration_manual.py
"""

import os
import sys
from pathlib import Path

# Add src to path for local imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from linear_sdk import LinearClient
from linear_sdk.exceptions import AuthenticationError


def test_authentication():
    """Test authentication with the provided API key."""
    print("🔑 Testing authentication...")

    api_key = os.environ.get("LINEAR_API_KEY")
    if not api_key:
        print("❌ No LINEAR_API_KEY environment variable set")
        print("Please set your Linear API key:")
        print("   LINEAR_API_KEY='your_key_here' python test_integration_manual.py")
        return False

    try:
        client = LinearClient(api_key=api_key)
        viewer = client.get_viewer()
        print(f"✅ Authentication successful!")
        print(f"   User: {viewer.name} ({viewer.email})")
        print(f"   Active: {viewer.active}")
        return True
    except AuthenticationError:
        print("❌ Authentication failed - check your API key")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False


def test_basic_operations(client):
    """Test basic read operations."""
    print("\n📋 Testing basic operations...")

    # Test teams
    try:
        teams = client.list_teams(limit=3)
        print(f"✅ Teams: Found {len(teams)} teams")
        if teams:
            print(f"   Example: {teams[0].name} ({teams[0].key})")
    except Exception as e:
        print(f"❌ Teams error: {e}")

    # Test projects
    try:
        projects = client.list_projects(limit=3)
        print(f"✅ Projects: Found {len(projects)} projects")
        if projects:
            print(f"   Example: {projects[0].name}")
    except Exception as e:
        print(f"❌ Projects error: {e}")

    # Test issues
    try:
        issues = client.list_issues(limit=3)
        print(f"✅ Issues: Found {len(issues)} issues")
        if issues:
            print(f"   Example: {issues[0].identifier} - {issues[0].title}")
    except Exception as e:
        print(f"❌ Issues error: {e}")


def test_dry_run_mode():
    """Test dry-run mode protection."""
    print("\n🚫 Testing dry-run mode...")

    api_key = os.environ.get("LINEAR_API_KEY")
    client = LinearClient(api_key=api_key, dry_run=True)

    try:
        # This should raise ReadOnlyError
        client.create_issue(title="Test Issue", team_id="test")
        print("❌ Dry-run mode failed - mutation was allowed")
    except Exception as e:
        if "dry-run mode" in str(e):
            print("✅ Dry-run mode working - mutations blocked")
        else:
            print(f"❌ Unexpected error: {e}")


def main():
    """Run the manual integration tests."""
    print("🧪 PyLinear Manual Integration Tests")
    print("=" * 40)

    # Test authentication
    if not test_authentication():
        return 1

    # Create client for other tests
    api_key = os.environ.get("LINEAR_API_KEY")
    client = LinearClient(api_key=api_key)

    # Test basic operations
    test_basic_operations(client)

    # Test dry-run mode
    test_dry_run_mode()

    print("\n✨ Manual integration tests completed!")
    print("\nTo record cassettes for automated tests:")
    print("   LINEAR_API_KEY='your_key' python -m pytest tests/integration/ --record")

    return 0


if __name__ == "__main__":
    sys.exit(main())
