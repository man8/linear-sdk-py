"""Unit tests for GraphQL query builders."""

import pytest

from linear_sdk.queries.builders import (
    IssueFilterBuilder,
    ProjectFilterBuilder,
    QueryBuilder,
    build_issue_query,
)


@pytest.mark.unit
class TestQueryBuilder:
    """Test cases for QueryBuilder."""

    def test_add_fields(self):
        """Test adding simple fields."""
        builder = QueryBuilder()
        builder.add_fields("id", "name", "email")

        result = builder.build()
        assert "id" in result
        assert "name" in result
        assert "email" in result

    def test_add_object(self):
        """Test adding object with nested fields."""
        builder = QueryBuilder()
        builder.add_object("user", ["id", "name", "email"])

        result = builder.build()
        assert "user {" in result
        assert "id" in result
        assert "name" in result
        assert "email" in result

    def test_add_connection(self):
        """Test adding connection field."""
        builder = QueryBuilder()
        builder.add_connection(
            "issues",
            ["id", "title", "identifier"],
            include_page_info=True,
        )

        result = builder.build()
        assert "issues {" in result
        assert "nodes {" in result
        assert "id" in result
        assert "title" in result
        assert "pageInfo {" in result
        assert "hasNextPage" in result
        assert "endCursor" in result

    def test_add_connection_with_args(self):
        """Test adding connection with arguments."""
        builder = QueryBuilder()
        builder.add_connection(
            "comments",
            ["id", "body"],
            args={"first": "$limit", "after": "$cursor"},
        )

        result = builder.build()
        assert "comments(first: $limit, after: $cursor)" in result

    def test_add_fragment(self):
        """Test adding fragment spread."""
        builder = QueryBuilder()
        builder.add_fragment("UserFragment")

        result = builder.build()
        assert "...UserFragment" in result
        assert "UserFragment" in builder._fragments

    def test_complex_query(self):
        """Test building a complex query."""
        builder = QueryBuilder()
        builder.add_fields("id", "identifier", "title")
        builder.add_object("assignee", ["id", "name"])
        builder.add_connection("labels", ["id", "name", "color"])
        builder.add_fragment("IssueFragment")

        result = builder.build()
        lines = result.split("\n")
        assert len(lines) > 5  # Should have multiple lines


@pytest.mark.unit
class TestIssueFilterBuilder:
    """Test cases for IssueFilterBuilder."""

    def test_team_filter(self):
        """Test filtering by team."""
        filter_obj = IssueFilterBuilder().team("team_123").build()

        assert filter_obj["team"]["id"]["eq"] == "team_123"

    def test_assignee_filter(self):
        """Test filtering by assignee."""
        filter_obj = IssueFilterBuilder().assignee("user_123").build()

        assert filter_obj["assignee"]["id"]["eq"] == "user_123"

    def test_state_type_filter(self):
        """Test filtering by state type."""
        filter_obj = IssueFilterBuilder().state_type("started").build()

        assert filter_obj["state"]["type"]["eq"] == "started"

    def test_priority_filters(self):
        """Test priority filtering."""
        # Exact priority
        filter_obj = IssueFilterBuilder().priority(3).build()
        assert filter_obj["priority"]["eq"] == 3

        # Priority greater than or equal
        filter_obj = IssueFilterBuilder().priority_gte(2).build()
        assert filter_obj["priority"]["gte"] == 2

    def test_due_date_filters(self):
        """Test due date filtering."""
        # Has due date
        filter_obj = IssueFilterBuilder().has_due_date(True).build()
        assert filter_obj["dueDate"]["null"] is False

        # Due before
        filter_obj = IssueFilterBuilder().due_date_before("2024-02-01").build()
        assert filter_obj["dueDate"]["lte"] == "2024-02-01"

        # Due after
        filter_obj = IssueFilterBuilder().due_date_after("2024-01-01").build()
        assert filter_obj["dueDate"]["gte"] == "2024-01-01"

    def test_label_filters(self):
        """Test label filtering."""
        # Has all labels
        filter_obj = IssueFilterBuilder().labels(["bug", "urgent"]).build()
        assert filter_obj["labels"]["every"]["id"]["in"] == ["bug", "urgent"]

        # Has specific label
        filter_obj = IssueFilterBuilder().has_label("bug").build()
        assert filter_obj["labels"]["some"]["id"]["eq"] == "bug"

    def test_relationship_filters(self):
        """Test relationship filtering."""
        # Project
        filter_obj = IssueFilterBuilder().project("proj_123").build()
        assert filter_obj["project"]["id"]["eq"] == "proj_123"

        # Parent
        filter_obj = IssueFilterBuilder().parent("issue_456").build()
        assert filter_obj["parent"]["id"]["eq"] == "issue_456"

        # Has parent
        filter_obj = IssueFilterBuilder().has_parent(False).build()
        assert filter_obj["parent"]["null"] is True

    def test_time_filters(self):
        """Test time-based filters."""
        # Created after
        filter_obj = IssueFilterBuilder().created_after("2024-01-01").build()
        assert filter_obj["createdAt"]["gte"] == "2024-01-01"

        # Updated after
        filter_obj = IssueFilterBuilder().updated_after("2024-01-15").build()
        assert filter_obj["updatedAt"]["gte"] == "2024-01-15"

        # Started
        filter_obj = IssueFilterBuilder().started(True).build()
        assert filter_obj["startedAt"]["null"] is False

        # Completed
        filter_obj = IssueFilterBuilder().completed(False).build()
        assert filter_obj["completedAt"]["null"] is True

    def test_complex_filter(self):
        """Test building a complex filter."""
        filter_obj = (
            IssueFilterBuilder()
            .team("team_123")
            .state_type("started")
            .priority_gte(2)
            .has_due_date(True)
            .labels(["bug"])
            .build()
        )

        assert filter_obj["team"]["id"]["eq"] == "team_123"
        assert filter_obj["state"]["type"]["eq"] == "started"
        assert filter_obj["priority"]["gte"] == 2
        assert filter_obj["dueDate"]["null"] is False
        assert filter_obj["labels"]["every"]["id"]["in"] == ["bug"]

    def test_sla_filter(self):
        """Test SLA breach filter."""
        filter_obj = IssueFilterBuilder().sla_breached(True).build()

        assert filter_obj["slaBreachesAt"]["lte"] == "now()"

    def test_search_query_filter(self):
        """Test text search filter."""
        filter_obj = IssueFilterBuilder().search_query("payment bug").build()

        assert filter_obj["searchableContent"]["contains"] == "payment bug"


@pytest.mark.unit
class TestProjectFilterBuilder:
    """Test cases for ProjectFilterBuilder."""

    def test_team_filter(self):
        """Test filtering by team."""
        filter_obj = ProjectFilterBuilder().team("team_123").build()

        assert filter_obj["team"]["id"]["eq"] == "team_123"

    def test_state_filters(self):
        """Test state filtering."""
        # Single state
        filter_obj = ProjectFilterBuilder().state("started").build()
        assert filter_obj["state"]["eq"] == "started"

        # Multiple states
        filter_obj = ProjectFilterBuilder().states(["planned", "started"]).build()
        assert filter_obj["state"]["in"] == ["planned", "started"]

    def test_lead_filter(self):
        """Test filtering by project lead."""
        filter_obj = ProjectFilterBuilder().lead("user_123").build()

        assert filter_obj["lead"]["id"]["eq"] == "user_123"

    def test_milestone_filter(self):
        """Test filtering by milestone."""
        filter_obj = ProjectFilterBuilder().has_milestone("milestone_123").build()

        assert filter_obj["milestones"]["some"]["id"]["eq"] == "milestone_123"

    def test_search_filter(self):
        """Test search query filter."""
        filter_obj = ProjectFilterBuilder().search_query("Q1 features").build()

        assert filter_obj["searchableContent"]["contains"] == "Q1 features"

    def test_complex_project_filter(self):
        """Test building a complex project filter."""
        filter_obj = (
            ProjectFilterBuilder()
            .team("team_123")
            .states(["planned", "started"])
            .lead("user_456")
            .search_query("payment")
            .build()
        )

        assert filter_obj["team"]["id"]["eq"] == "team_123"
        assert filter_obj["state"]["in"] == ["planned", "started"]
        assert filter_obj["lead"]["id"]["eq"] == "user_456"
        assert filter_obj["searchableContent"]["contains"] == "payment"


@pytest.mark.unit
class TestBuildIssueQuery:
    """Test cases for build_issue_query helper."""

    def test_basic_fields(self):
        """Test query with basic fields only."""
        query = build_issue_query()

        # Should always include basic fields
        assert "id" in query
        assert "identifier" in query
        assert "title" in query
        assert "url" in query
        assert "createdAt" in query
        assert "updatedAt" in query

    def test_custom_fields(self):
        """Test query with custom fields."""
        query = build_issue_query(fields=["priority", "estimate", "dueDate"])

        assert "priority" in query
        assert "estimate" in query
        assert "dueDate" in query

    def test_include_relations(self):
        """Test query with relations."""
        query = build_issue_query(include_relations=True)

        assert "assignee {" in query
        assert "creator {" in query
        assert "state {" in query
        assert "team {" in query
        assert "labels {" in query

    def test_include_comments(self):
        """Test query with comments."""
        query = build_issue_query(include_comments=True)

        assert "comments(first: 10) {" in query
        assert "body" in query
        assert "user {" in query

    def test_include_attachments(self):
        """Test query with attachments."""
        query = build_issue_query(include_attachments=True)

        assert "attachments(first: 10) {" in query
        assert "url" in query
        assert "title" in query

    def test_full_query(self):
        """Test query with all options."""
        query = build_issue_query(
            fields=["priority", "estimate"],
            include_relations=True,
            include_comments=True,
            include_attachments=True,
        )

        # Check all components are present
        assert "priority" in query
        assert "estimate" in query
        assert "assignee {" in query
        assert "comments(first: 10) {" in query
        assert "attachments(first: 10) {" in query
