#!/usr/bin/env python3
"""
Example script demonstrating various read operations with PyLinear.

This script shows how to use different read-only operations available
in the PyLinear client. Perfect for testing with a read-only API token.
"""

import os
import sys
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

# Add parent directory to path to import local pylinear
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from linear_sdk import LinearClient
from linear_sdk.exceptions import LinearAPIError

# Load environment variables from .env file
load_dotenv()


def print_separator(title: str):
    """Print a formatted section separator."""
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print("=" * 60)


def test_viewer_info(client: LinearClient):
    """Test getting authenticated user information."""
    print_separator("Viewer Information")

    viewer = client.get_viewer()
    print(f"Name: {viewer.name}")
    print(f"Email: {viewer.email}")
    print(f"ID: {viewer.id}")
    print(f"Active: {viewer.active}")
    print(f"Admin: {viewer.admin}")
    print(f"Created: {viewer.created_at}")


def test_teams(client: LinearClient):
    """Test listing and fetching teams."""
    print_separator("Teams")

    # List teams
    teams = list(client.list_teams(limit=10))
    print(f"\nFound {len(teams)} teams:")

    for team in teams:
        print(f"\n  Team: {team.name} ({team.key})")
        print(f"    ID: {team.id}")
        print(f"    Description: {team.description or 'No description'}")
        print(f"    Members: {getattr(team, 'member_count', 'N/A')}")

        # Get team details
        if teams:
            team_detail = client.get_team(team.id)
            print(f"    Timezone: {team_detail.timezone}")

    return teams


def test_issues(client: LinearClient, team_id: Optional[str]):
    """Test listing issues with various filters."""
    print_separator("Issues")

    # Recent issues
    print("\nRecent issues:")
    issues = list(client.list_issues(team_id=team_id, limit=5))

    for issue in issues:
        print(f"\n  {issue.identifier}: {issue.title}")
        print(f"    State: {issue.state.name if issue.state else 'No state'}")
        print(f"    Priority: {issue.priority_label}")
        print(f"    Created: {issue.created_at}")
        print(
            f"    Labels: {', '.join(label.name for label in issue.labels) if issue.labels else 'None'}",
        )

    # Issues by state
    if issues and issues[0].state:
        state_name = issues[0].state.name
        state_type = issues[0].state.type
        print(f"\n\nIssues in state '{state_name}' (type: {state_type}):")
        state_issues = list(client.list_issues(team_id=team_id, state_type=state_type, limit=3))
        for issue in state_issues:
            print(f"  - {issue.identifier}: {issue.title}")

    return issues


def test_projects(client: LinearClient):
    """Test listing and fetching projects."""
    print_separator("Projects")

    projects = list(client.list_projects(limit=5))
    print(f"\nFound {len(projects)} projects:")

    for project in projects:
        print(f"\n  Project: {project.name}")
        print(f"    ID: {project.id}")
        print(f"    State: {project.state}")
        print(f"    Progress: {project.progress:.1%}" if project.progress else "    Progress: N/A")

        # Get project details
        if project.id:
            project_detail = client.get_project(project.id)
            print(
                f"    Description: {project_detail.description[:100] if project_detail.description else 'No description'}...",
            )

    return projects


def test_cycles(client: LinearClient, team_id: str):
    """Test listing cycles."""
    print_separator("Cycles")

    # Current cycle
    current_cycles = list(client.list_cycles(team_id=team_id, current=True))
    if current_cycles:
        cycle = current_cycles[0]
        print(f"\nCurrent cycle: {cycle.name}")
        print(f"  Number: {cycle.number}")
        print(f"  Start: {cycle.starts_at}")
        print(f"  End: {cycle.ends_at}")

    # All cycles
    all_cycles = list(client.list_cycles(team_id=team_id, limit=5))
    print(f"\nRecent cycles ({len(all_cycles)} total):")
    for cycle in all_cycles:
        print(f"  - Cycle {cycle.number}: {cycle.name}")


def test_labels(client: LinearClient):
    """Test listing labels."""
    print_separator("Labels")

    labels = list(client.list_labels(limit=10))
    print(f"\nFound {len(labels)} labels:")

    for label in labels:
        print(f"  - {label.name}")
        print(f"    Color: {label.color}")
        print(f"    Description: {label.description or 'No description'}")


def test_users(client: LinearClient):
    """Test listing users."""
    print_separator("Users")

    users = list(client.list_users(limit=10))
    print(f"\nFound {len(users)} users:")

    for user in users:
        print(f"  - {user.name} ({user.email})")
        print(f"    Active: {user.active}")
        print(f"    Admin: {user.admin}")


def test_workflows(client: LinearClient, team_id: str):
    """Test listing workflow states."""
    print_separator("Workflow States")

    states = list(client.list_workflow_states(team_id=team_id))
    print(f"\nFound {len(states)} workflow states:")

    # Group by type
    by_type = {}
    for state in states:
        state_type = state.type
        if state_type not in by_type:
            by_type[state_type] = []
        by_type[state_type].append(state)

    for state_type, states_list in by_type.items():
        print(f"\n  {state_type}:")
        for state in states_list:
            print(f"    - {state.name} (position: {state.position})")


def test_search(client: LinearClient, query: str):
    """Test search functionality."""
    print_separator("Search")

    print(f"\nSearching for: '{query}'")
    results = client.search_issues(query=query, limit=5)
    issues = list(results)

    print(f"Found {len(issues)} matching issues:")
    for issue in issues:
        print(f"  - {issue.identifier}: {issue.title}")
        print(f"    Team: {issue.team.name if issue.team else 'No team'}")


def main():
    """Run all test operations."""
    # Get API key
    api_key = os.environ.get("LINEAR_API_KEY")
    if not api_key:
        print("ERROR: LINEAR_API_KEY environment variable not set")
        sys.exit(1)

    try:
        # Initialize client
        client = LinearClient(api_key=api_key)

        # Test viewer info
        test_viewer_info(client)

        # Test teams and get first team ID
        teams = test_teams(client)
        team_id = teams[0].id if teams else None

        if team_id:
            # Test issues
            test_issues(client, team_id)

            # Test cycles
            test_cycles(client, team_id)

            # Test workflows
            test_workflows(client, team_id)

        # Test projects
        test_projects(client)

        # Test labels
        test_labels(client)

        # Test users
        test_users(client)

        # Test search
        test_search(client)

        print("\n\n✓ All read operations completed successfully!")

    except LinearAPIError as e:
        print(f"\n✗ API Error: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {type(e).__name__}: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
