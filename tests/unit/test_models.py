"""Unit tests for Pydantic models."""

from datetime import date, datetime

import pytest
from pydantic import ValidationError

from linear_sdk.models.base import PageInfo
from linear_sdk.models.cycle import Cycle
from linear_sdk.models.issue import Issue, IssueCreateInput, IssueUpdateInput
from linear_sdk.models.label import Label
from linear_sdk.models.project import Project
from linear_sdk.models.user import Team, User
from linear_sdk.models.workflow import WorkflowState


@pytest.mark.unit
class TestIssueModel:
    """Test cases for Issue model."""

    def test_issue_from_dict(self, mock_issue_data):
        """Test creating an Issue from dictionary data."""
        issue = Issue(**mock_issue_data)

        assert issue.id == "issue_123"
        assert issue.identifier == "EX-1234"
        assert issue.title == "Test Issue"
        assert issue.priority == 2
        assert issue.priority_label == "High"
        assert issue.estimate == 3.0
        assert issue.sub_issue_count == 0
        assert isinstance(issue.created_at, datetime)

    def test_issue_priority_validation(self, mock_issue_data):
        """Test that invalid priority values are rejected."""
        mock_issue_data["priority"] = 5  # Invalid (should be 0-4)

        with pytest.raises(ValidationError) as exc_info:
            Issue(**mock_issue_data)

        assert "Priority must be between 0 and 4" in str(exc_info.value)

    def test_issue_create_input(self):
        """Test IssueCreateInput model."""
        input_data = IssueCreateInput(
            title="New Issue",
            teamId="team_123",
            description="Test description",
            priority=2,
            labelIds=["bug", "urgent"],
        )

        assert input_data.title == "New Issue"
        assert input_data.team_id == "team_123"
        assert input_data.priority == 2
        assert input_data.label_ids == ["bug", "urgent"]

    def test_issue_update_input_optional_fields(self):
        """Test IssueUpdateInput with optional fields."""
        input_data = IssueUpdateInput(title="Updated Title")

        assert input_data.title == "Updated Title"
        assert input_data.description is None
        assert input_data.priority is None

    def test_issue_date_validation(self, mock_issue_data):
        """Test issue date validation."""
        # Valid case: completed after started
        mock_issue_data["startedAt"] = "2024-01-01T00:00:00.000Z"
        mock_issue_data["completedAt"] = "2024-01-02T00:00:00.000Z"
        issue = Issue(**mock_issue_data)
        assert issue.started_at < issue.completed_at

        # Invalid case: completed before started
        mock_issue_data["completedAt"] = "2023-12-31T00:00:00.000Z"
        with pytest.raises(ValidationError) as exc_info:
            Issue(**mock_issue_data)
        assert "completed_at cannot be before started_at" in str(exc_info.value)

    def test_issue_with_relationships(self, mock_issue_data, mock_user_data):
        """Test issue with related objects."""
        mock_issue_data["assignee"] = mock_user_data
        mock_issue_data["labels"] = [
            {
                "id": "label_1",
                "name": "bug",
                "color": "#e74c3c",
                "description": "Bug reports",
                "issueCount": 10,
                "createdAt": "2023-01-01T00:00:00.000Z",
                "updatedAt": "2023-01-01T00:00:00.000Z",
            },
        ]

        issue = Issue(**mock_issue_data)
        assert issue.assignee.name == "Test User"
        assert len(issue.labels) == 1
        assert issue.labels[0].name == "bug"

    def test_issue_alias_fields(self, mock_issue_data):
        """Test that alias fields are properly handled."""
        # Use camelCase field names (as they come from API)
        data = {
            **mock_issue_data,
            "branchName": "test-branch",
            "subIssueCount": 5,
            "commentCount": 10,
            "dueDate": "2024-02-01",
        }

        issue = Issue(**data)
        assert issue.branch_name == "test-branch"
        assert issue.sub_issue_count == 5
        assert issue.comment_count == 10
        assert issue.due_date == date(2024, 2, 1)


@pytest.mark.unit
class TestUserModel:
    """Test cases for User model."""

    def test_user_from_dict(self, mock_user_data):
        """Test creating a User from dictionary data."""
        user = User(**mock_user_data)

        assert user.id == "user_123"
        assert user.email == "test@example.com"
        assert user.name == "Test User"
        assert user.display_name == "Test"
        assert user.active is True
        assert user.admin is False
        assert user.is_me is True

    def test_user_optional_fields(self):
        """Test user with minimal required fields."""
        minimal_data = {
            "id": "user_456",
            "email": "minimal@example.com",
            "name": "Minimal User",
            "displayName": "Minimal",
            "createdAt": "2024-01-01T00:00:00.000Z",
            "updatedAt": "2024-01-01T00:00:00.000Z",
        }

        user = User(**minimal_data)
        assert user.timezone is None
        assert user.description is None
        assert user.status_emoji is None
        assert user.teams == []


@pytest.mark.unit
class TestTeamModel:
    """Test cases for Team model."""

    def test_team_from_dict(self, mock_team_data):
        """Test creating a Team from dictionary data."""
        team = Team(**mock_team_data)

        assert team.id == "team_123"
        assert team.key == "EX"
        assert team.name == "Example Team"
        assert team.cycle_enabled is True
        assert team.cycle_duration == 14
        assert team.issue_estimation_type == "points"

    def test_team_with_active_cycle(self, mock_team_data):
        """Test team with active cycle."""
        mock_team_data["activeCycle"] = {
            "id": "cycle_123",
            "number": 42,
            "name": "Sprint 42",
            "startDate": "2024-01-01",
            "endDate": "2024-01-14",
            "createdAt": "2024-01-01T00:00:00.000Z",
            "updatedAt": "2024-01-01T00:00:00.000Z",
            "team": {
                "id": "team_123",
                "key": "EX",
                "name": "Example Team",
                "createdAt": "2023-01-01T00:00:00.000Z",
                "updatedAt": "2023-01-01T00:00:00.000Z",
            },
        }

        team = Team(**mock_team_data)
        assert team.active_cycle is not None
        assert team.active_cycle.number == 42


@pytest.mark.unit
class TestProjectModel:
    """Test cases for Project model."""

    def test_project_from_dict(self, mock_project_data):
        """Test creating a Project from dictionary data."""
        project = Project(**mock_project_data)

        assert project.id == "proj_123"
        assert project.name == "Q1 2024 Features"
        assert project.state == "started"
        assert project.progress == 25.0
        assert project.scope == 100.0
        assert project.issue_count == 20
        assert project.completed_issue_count == 5

    def test_project_with_dates(self, mock_project_data):
        """Test Project with start and target dates."""
        project = Project(**mock_project_data)

        assert isinstance(project.start_date, date)
        assert isinstance(project.target_date, date)
        assert project.start_date.year == 2024
        assert project.target_date.month == 3

    def test_project_date_validation(self, mock_project_data):
        """Test project date validation."""
        # Invalid: target date before start date
        mock_project_data["startDate"] = "2024-03-31"
        mock_project_data["targetDate"] = "2024-01-01"

        with pytest.raises(ValidationError) as exc_info:
            Project(**mock_project_data)

        assert "target_date cannot be before start_date" in str(exc_info.value)


@pytest.mark.unit
class TestCycleModel:
    """Test cases for Cycle model."""

    def test_cycle_creation(self):
        """Test creating a Cycle."""
        cycle_data = {
            "id": "cycle_123",
            "number": 42,
            "name": "Sprint 42",
            "startDate": "2024-01-15",
            "endDate": "2024-01-29",
            "progress": 50.0,
            "scope": 100.0,
            "completedScope": 50.0,
            "isActive": True,
            "isPast": False,
            "isFuture": False,
            "isNext": False,
            "isPrevious": False,
            "issueCount": 20,
            "completedIssueCount": 10,
            "createdAt": "2024-01-15T00:00:00.000Z",
            "updatedAt": "2024-01-20T00:00:00.000Z",
            "team": {
                "id": "team_123",
                "key": "EX",
                "name": "Example Team",
                "createdAt": "2023-01-01T00:00:00.000Z",
                "updatedAt": "2023-01-01T00:00:00.000Z",
            },
        }

        cycle = Cycle(**cycle_data)
        assert cycle.number == 42
        assert cycle.is_active is True
        assert cycle.progress == 50.0
        assert isinstance(cycle.start_date, date)
        assert isinstance(cycle.end_date, date)


@pytest.mark.unit
class TestWorkflowStateModel:
    """Test cases for WorkflowState model."""

    def test_workflow_state_creation(self):
        """Test creating a WorkflowState."""
        state_data = {
            "id": "state_123",
            "name": "In Progress",
            "type": "started",
            "color": "#f2c94c",
            "position": 2.0,
            "issueCount": 42,
            "createdAt": "2023-01-01T00:00:00.000Z",
            "updatedAt": "2023-01-01T00:00:00.000Z",
            "team": {
                "id": "team_123",
                "key": "EX",
                "name": "Example Team",
                "createdAt": "2023-01-01T00:00:00.000Z",
                "updatedAt": "2023-01-01T00:00:00.000Z",
            },
        }

        state = WorkflowState(**state_data)
        assert state.name == "In Progress"
        assert state.type == "started"
        assert state.position == 2.0


@pytest.mark.unit
class TestLabelModel:
    """Test cases for Label model."""

    def test_label_creation(self):
        """Test creating a Label."""
        label_data = {
            "id": "label_123",
            "name": "bug",
            "color": "#e74c3c",
            "description": "Bug reports",
            "issueCount": 25,
            "createdAt": "2023-01-01T00:00:00.000Z",
            "updatedAt": "2023-01-01T00:00:00.000Z",
        }

        label = Label(**label_data)
        assert label.name == "bug"
        assert label.color == "#e74c3c"
        assert label.issue_count == 25

    def test_label_with_hierarchy(self):
        """Test label with parent."""
        label_data = {
            "id": "label_456",
            "name": "frontend-bug",
            "color": "#e74c3c",
            "issueCount": 10,
            "parent": {
                "id": "label_123",
                "name": "bug",
                "color": "#e74c3c",
                "issueCount": 25,
                "createdAt": "2023-01-01T00:00:00.000Z",
                "updatedAt": "2023-01-01T00:00:00.000Z",
            },
            "createdAt": "2023-01-01T00:00:00.000Z",
            "updatedAt": "2023-01-01T00:00:00.000Z",
        }

        label = Label(**label_data)
        assert label.parent is not None
        assert label.parent.name == "bug"


@pytest.mark.unit
class TestBaseModels:
    """Test cases for base models."""

    def test_page_info(self):
        """Test PageInfo model."""
        page_info = PageInfo(
            hasNextPage=True,
            hasPreviousPage=False,
            startCursor="cursor_start",
            endCursor="cursor_end",
        )

        assert page_info.has_next_page is True
        assert page_info.has_previous_page is False
        assert page_info.start_cursor == "cursor_start"

    def test_connection(self, mock_issue_data):
        """Test Connection model."""
        from linear_sdk.models.issue import IssueConnection

        connection_data = {
            "nodes": [mock_issue_data],
            "pageInfo": {
                "hasNextPage": False,
                "hasPreviousPage": False,
                "startCursor": "start",
                "endCursor": "end",
            },
        }

        connection = IssueConnection(**connection_data)
        assert len(connection.nodes) == 1
        assert isinstance(connection.nodes[0], Issue)
        assert connection.page_info.has_next_page is False
