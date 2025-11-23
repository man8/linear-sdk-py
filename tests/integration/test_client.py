"""Integration tests for LinearClient.

These tests use pytest-recorder to record/replay HTTP interactions.
They test the actual client implementation against the Linear API.
"""


import pytest


@pytest.mark.integration
@pytest.mark.read_only
class TestLinearClientAuthentication:
    """Test authentication and client initialization."""

    @pytest.mark.vcr
    def test_valid_authentication(self, linear_client):
        """Test that valid API key authenticates successfully."""
        viewer = linear_client.get_viewer()
        assert viewer.id is not None
        assert viewer.email is not None
        assert viewer.name is not None
        assert isinstance(viewer.active, bool)

    @pytest.mark.vcr
    def test_invalid_authentication(self):
        """Test that invalid API key raises AuthenticationError."""
        from linear_sdk import LinearClient
        from linear_sdk.exceptions import AuthenticationError

        with pytest.raises(AuthenticationError):
            client = LinearClient(api_key="invalid_key_12345")
            client.get_viewer()


@pytest.mark.integration
@pytest.mark.read_only
class TestLinearClientIssues:
    """Test issue-related operations."""

    @pytest.mark.vcr
    def test_list_issues(self, linear_client):
        """Test listing issues."""
        issues = linear_client.list_issues(limit=5)
        assert isinstance(issues, list)
        if issues:  # Only test if there are issues
            issue = issues[0]
            assert hasattr(issue, 'id')
            assert hasattr(issue, 'identifier')
            assert hasattr(issue, 'title')
            assert hasattr(issue, 'state')

    @pytest.mark.vcr
    def test_list_issues_with_filters(self, linear_client):
        """Test listing issues with filters."""
        # Get teams first to use for filtering
        teams = linear_client.list_teams(limit=1)
        if teams:
            team_issues = linear_client.list_issues(team_id=teams[0].id, limit=3)
            assert isinstance(team_issues, list)

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_search_issues(self, read_only_client):
        """Test searching issues."""
        # TODO: Implement
        # results = read_only_client.search_issues(
        #     query="bug",
        #     team_id="team_123",
        #     limit=5
        # )
        # assert isinstance(results, list)

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_issue_pagination(self, read_only_client):
        """Test paginating through issues."""
        # TODO: Implement
        # # Get first page
        # page1 = read_only_client.list_issues(limit=5)
        # assert len(page1) <= 5
        #
        # # Get second page if available
        # if hasattr(page1, 'has_next'):
        #     page2 = read_only_client.list_issues(
        #         limit=5,
        #         cursor=page1.next_cursor
        #     )
        #     assert page2[0].id != page1[0].id

    @pytest.mark.skip(reason="Not implemented yet")
    def test_create_issue_blocked_in_read_only(self, read_only_client):
        """Test that create operations are blocked in read-only mode."""
        # TODO: Implement
        # with pytest.raises(ReadOnlyError):
        #     read_only_client.create_issue(
        #         title="Test Issue",
        #         team_id="team_123"
        #     )


@pytest.mark.integration
@pytest.mark.read_only
class TestLinearClientProjects:
    """Test project-related operations."""

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_get_project(self, read_only_client):
        """Test getting a single project."""
        # TODO: Implement
        # project = read_only_client.get_project("backend-refactor")
        # assert project.name is not None

    @pytest.mark.vcr
    def test_list_projects(self, linear_client):
        """Test listing projects."""
        projects = linear_client.list_projects(limit=5)
        assert isinstance(projects, list)
        if projects:  # Only test if there are projects
            project = projects[0]
            assert hasattr(project, 'id')
            assert hasattr(project, 'name')
        # projects = read_only_client.list_projects(
        #     team_id="team_123",
        #     state="started"
        # )
        # assert isinstance(projects, list)

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_project_issues(self, read_only_client):
        """Test getting issues for a project."""
        # TODO: Implement
        # issues = read_only_client.get_project_issues(
        #     project_id="proj_123",
        #     limit=10
        # )
        # assert isinstance(issues, list)


@pytest.mark.integration
@pytest.mark.read_only
class TestLinearClientUsers:
    """Test user and team operations."""

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_get_viewer(self, read_only_client):
        """Test getting the current user."""
        # TODO: Implement
        # viewer = read_only_client.get_viewer()
        # assert isinstance(viewer, User)
        # assert viewer.is_me is True

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_get_user(self, read_only_client):
        """Test getting a specific user."""
        # TODO: Implement
        # user = read_only_client.get_user("user_123")
        # assert isinstance(user, User)

    @pytest.mark.vcr
    def test_list_teams(self, linear_client):
        """Test listing teams."""
        teams = linear_client.list_teams(limit=5)
        assert isinstance(teams, list)
        if teams:  # Only test if there are teams
            team = teams[0]
            assert hasattr(team, 'id')
            assert hasattr(team, "key")
            assert hasattr(team, 'name')

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_team_members(self, read_only_client):
        """Test getting team members."""
        # TODO: Implement
        # members = read_only_client.get_team_members("team_123")
        # assert isinstance(members, list)
        # assert all(isinstance(m, User) for m in members)


@pytest.mark.integration
@pytest.mark.read_only
class TestLinearClientCycles:
    """Test cycle-related operations."""

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_get_current_cycle(self, read_only_client):
        """Test getting current cycle for a team."""
        # TODO: Implement
        # cycle = read_only_client.get_current_cycle("team_123")
        # if cycle:
        #     assert cycle.is_active is True

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_list_cycles(self, read_only_client):
        """Test listing cycles."""
        # TODO: Implement
        # cycles = read_only_client.list_cycles(
        #     team_id="team_123",
        #     is_active=True
        # )
        # assert isinstance(cycles, list)


@pytest.mark.integration
@pytest.mark.read_only
class TestLinearClientLabels:
    """Test label-related operations."""

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_list_labels(self, read_only_client):
        """Test listing labels."""
        # TODO: Implement
        # labels = read_only_client.list_labels()
        # assert isinstance(labels, list)

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_search_labels(self, read_only_client):
        """Test searching labels."""
        # TODO: Implement
        # results = read_only_client.search_labels("bug")
        # assert isinstance(results, list)
        # assert all("bug" in l.name.lower() for l in results)


@pytest.mark.integration
@pytest.mark.read_only
class TestLinearClientWorkflows:
    """Test workflow state operations."""

    @pytest.mark.vcr
    @pytest.mark.skip(reason="Not implemented yet")
    def test_get_team_states(self, read_only_client):
        """Test getting workflow states for a team."""
        # TODO: Implement
        # states = read_only_client.get_team_states("team_123")
        # assert isinstance(states, list)
        # assert all(hasattr(s, 'type') for s in states)


@pytest.mark.integration
class TestLinearClientWriteOperations:
    """Test write operations (when not in read-only mode).

    These tests should be run carefully and may need special handling
    to avoid creating real data in Linear.
    """

    @pytest.mark.write
    @pytest.mark.skip(reason="Not implemented yet")
    def test_create_issue_mock(self):
        """Test issue creation with mocked client."""
        # TODO: This test should use mocking to avoid real API calls
        # from linear_sdk import LinearClient
        #
        # with patch.object(LinearClient, '_execute_mutation') as mock_execute:
        #     mock_execute.return_value = {
        #         "issueCreate": {
        #             "success": True,
        #             "issue": {"id": "issue_123", "identifier": "EX-1234"}
        #         }
        #     }
        #
        #     client = LinearClient(api_key="test", read_only=False)
        #     issue = client.create_issue(
        #         title="Test Issue",
        #         team_id="team_123"
        #     )
        #
        #     assert issue.identifier == "EX-1234"

    @pytest.mark.write
    @pytest.mark.skip(reason="Not implemented yet")
    def test_update_issue_mock(self):
        """Test issue update with mocked client."""
        # TODO: Implement with mocking


@pytest.mark.integration
class TestLinearClientErrorHandling:
    """Test error handling and edge cases."""

    @pytest.mark.skip(reason="Not implemented yet")
    def test_network_error_handling(self, read_only_client):
        """Test handling of network errors."""
        # TODO: Test timeout and connection errors

    @pytest.mark.skip(reason="Not implemented yet")
    def test_graphql_error_handling(self, read_only_client):
        """Test handling of GraphQL errors."""
        # TODO: Test malformed queries, field errors, etc.

    @pytest.mark.skip(reason="Not implemented yet")
    def test_rate_limit_handling(self, read_only_client):
        """Test handling of rate limits."""
        # TODO: Test rate limit responses
