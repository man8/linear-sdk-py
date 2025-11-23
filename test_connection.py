#!/usr/bin/env python3
"""Test script to verify Linear API connection and basic operations."""

import os
import sys
import traceback
from datetime import datetime

# Add the src directory to the path so we can import linear_sdk
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

# Try to load environment variables from .env file
try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass  # dotenv not available, will use system environment

from linear_sdk import LinearClient
from linear_sdk.exceptions import LinearAPIError, ReadOnlyError


def main():
    """Run connection tests."""
    # Get API key from environment
    api_key = os.getenv("LINEAR_API_KEY")

    if not api_key:
        print("ERROR: LINEAR_API_KEY environment variable not set")
        print("\nPlease either:")
        print("1. Set the environment variable: export LINEAR_API_KEY='your_key_here'")
        print("2. Create a .env file with: LINEAR_API_KEY=your_key_here")
        print("\nYou can get an API key from: https://linear.app/settings/api")
        print("For testing, use a key with 'Read' permissions only.")
        sys.exit(1)

    print("=== PyLinear Connection Test ===\n")
    print(f"API Key: {api_key[:12]}..." + "*" * (len(api_key) - 12))

    try:
        # Initialize client
        print("\n1. Initializing Linear client...")
        client = LinearClient(api_key=api_key)
        print("   ✓ Client initialized successfully")

        # Test authentication by getting viewer info
        print("\n2. Testing authentication...")
        viewer = client.get_viewer()
        print("   ✓ Authentication successful!")
        print(f"   Logged in as: {viewer.name} ({viewer.email})")

        # List teams
        print("\n3. Fetching teams...")
        teams = list(client.list_teams(limit=5))
        print(f"   ✓ Found {len(teams)} team(s):")
        for team in teams:
            print(f"      - {team.name} ({team.key})")

        if teams:
            # Get issues from the first team
            team = teams[0]
            print(f"\n4. Fetching recent issues from '{team.name}'...")
            issues = list(client.list_issues(team_id=team.id, limit=5))
            print(f"   ✓ Found {len(issues)} issue(s):")
            for issue in issues:
                # Truncate title if too long
                title = issue.title[:50] + "..." if len(issue.title) > 50 else issue.title
                print(f"      - {issue.identifier}: {title}")

        # Test dry-run mode
        print("\n5. Testing dry-run mode (mutation blocking)...")
        dry_client = LinearClient(api_key=api_key, dry_run=True)
        try:
            # This should fail in dry-run mode
            dry_client.create_issue(
                title="Test Issue",
                team_id=teams[0].id if teams else "dummy-id",
            )
            print("   ✗ ERROR: Dry-run mode did not block mutation!")
        except ReadOnlyError as e:
            print("   ✓ Dry-run mode correctly blocked mutation")
            print(f"      Error: {e}")

        print("\n=== All tests passed! ===")
        print("\nYour PyLinear setup is working correctly.")
        print("You can now use the client for testing and development.")

    except LinearAPIError as e:
        print(f"\n✗ API Error: {e}")
        print("\nPlease check:")
        print("- Your API key is valid")
        print("- You have the necessary permissions")
        print("- Your network connection is working")
        traceback.print_exc()
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {type(e).__name__}: {e}")
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
