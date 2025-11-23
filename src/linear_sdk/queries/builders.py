"""GraphQL query builders for dynamic query construction."""

from __future__ import annotations

from typing import Any


class QueryBuilder:
    """Base class for building GraphQL queries dynamically."""

    def __init__(self):
        """Initialize the query builder."""
        self._selections: list[str] = []
        self._fragments: set[str] = set()
        self._variables: dict[str, Any] = {}

    def add_field(self, field: str) -> QueryBuilder:
        """Add a field to the selection set."""
        self._selections.append(field)
        return self

    def add_fields(self, *fields: str) -> QueryBuilder:
        """Add multiple fields to the selection set."""
        self._selections.extend(fields)
        return self

    def add_object(self, field: str, selections: list[str] | None = None) -> QueryBuilder:
        """Add an object field with nested selections."""
        if selections:
            nested = "\n    ".join(selections)
            self._selections.append(f"{field} {{\n    {nested}\n}}")
        else:
            self._selections.append(field)
        return self

    def add_connection(
        self,
        field: str,
        node_selections: list[str],
        include_page_info: bool = True,
        args: dict[str, Any] | None = None,
    ) -> QueryBuilder:
        """Add a connection field with nodes and pageInfo."""
        arg_str = ""
        if args:
            arg_parts = []
            for key, value in args.items():
                if isinstance(value, str) and value.startswith("$"):
                    # It's a variable reference
                    arg_parts.append(f"{key}: {value}")
                elif isinstance(value, str):
                    # It's a string literal value
                    arg_parts.append(f'{key}: "{value}"')
                else:
                    # It's a non-string literal value (int, float, bool)
                    arg_parts.append(f"{key}: {value}")
            arg_str = f"({', '.join(arg_parts)})"

        nodes = "\n      ".join(node_selections)
        selection = f"{field}{arg_str} {{\n    nodes {{\n      {nodes}\n    }}"

        if include_page_info:
            selection += "\n    pageInfo {\n      hasNextPage\n      endCursor\n    }"

        selection += "\n  }"
        self._selections.append(selection)
        return self

    def add_fragment(self, fragment_name: str) -> QueryBuilder:
        """Add a fragment spread."""
        self._selections.append(f"...{fragment_name}")
        self._fragments.add(fragment_name)
        return self

    def build(self) -> str:
        """Build the final selection set."""
        return "\n  ".join(self._selections)


class IssueFilterBuilder:
    """Builder for IssueFilter input type."""

    def __init__(self):
        """Initialize the filter builder."""
        self._filter: dict[str, Any] = {}

    def team(self, team_id: str) -> IssueFilterBuilder:
        """Filter by team ID."""
        self._filter["team"] = {"id": {"eq": team_id}}
        return self

    def assignee(self, user_id: str) -> IssueFilterBuilder:
        """Filter by assignee ID."""
        self._filter["assignee"] = {"id": {"eq": user_id}}
        return self

    def creator(self, user_id: str) -> IssueFilterBuilder:
        """Filter by creator ID."""
        self._filter["creator"] = {"id": {"eq": user_id}}
        return self

    def state(self, state_id: str) -> IssueFilterBuilder:
        """Filter by state ID."""
        self._filter["state"] = {"id": {"eq": state_id}}
        return self

    def state_type(self, state_type: str) -> IssueFilterBuilder:
        """Filter by state type (backlog, unstarted, started, completed, canceled)."""
        self._filter["state"] = {"type": {"eq": state_type}}
        return self

    def states(self, state_ids: list[str]) -> IssueFilterBuilder:
        """Filter by multiple state IDs."""
        self._filter["state"] = {"id": {"in": state_ids}}
        return self

    def priority(self, priority: int) -> IssueFilterBuilder:
        """Filter by priority (0-4)."""
        self._filter["priority"] = {"eq": priority}
        return self

    def priority_gte(self, priority: int) -> IssueFilterBuilder:
        """Filter by priority greater than or equal to."""
        self._filter["priority"] = {"gte": priority}
        return self

    def has_due_date(self, has: bool = True) -> IssueFilterBuilder:
        """Filter by presence of due date."""
        if has:
            self._filter["dueDate"] = {"null": False}
        else:
            self._filter["dueDate"] = {"null": True}
        return self

    def due_date_before(self, date: str) -> IssueFilterBuilder:
        """Filter by due date before a date."""
        self._filter["dueDate"] = {"lte": date}
        return self

    def due_date_after(self, date: str) -> IssueFilterBuilder:
        """Filter by due date after a date."""
        self._filter["dueDate"] = {"gte": date}
        return self

    def labels(self, label_ids: list[str]) -> IssueFilterBuilder:
        """Filter by label IDs (issues must have all specified labels)."""
        self._filter["labels"] = {"every": {"id": {"in": label_ids}}}
        return self

    def has_label(self, label_id: str) -> IssueFilterBuilder:
        """Filter by having a specific label."""
        self._filter["labels"] = {"some": {"id": {"eq": label_id}}}
        return self

    def project(self, project_id: str) -> IssueFilterBuilder:
        """Filter by project ID."""
        self._filter["project"] = {"id": {"eq": project_id}}
        return self

    def milestone(self, milestone_id: str) -> IssueFilterBuilder:
        """Filter by milestone ID."""
        self._filter["milestone"] = {"id": {"eq": milestone_id}}
        return self

    def cycle(self, cycle_id: str) -> IssueFilterBuilder:
        """Filter by cycle ID."""
        self._filter["cycle"] = {"id": {"eq": cycle_id}}
        return self

    def parent(self, parent_id: str) -> IssueFilterBuilder:
        """Filter by parent issue ID."""
        self._filter["parent"] = {"id": {"eq": parent_id}}
        return self

    def has_parent(self, has: bool = True) -> IssueFilterBuilder:
        """Filter by presence of parent issue."""
        if has:
            self._filter["parent"] = {"null": False}
        else:
            self._filter["parent"] = {"null": True}
        return self

    def estimate_gte(self, estimate: float) -> IssueFilterBuilder:
        """Filter by estimate greater than or equal to."""
        self._filter["estimate"] = {"gte": estimate}
        return self

    def created_after(self, date: str) -> IssueFilterBuilder:
        """Filter by creation date after."""
        self._filter["createdAt"] = {"gte": date}
        return self

    def updated_after(self, date: str) -> IssueFilterBuilder:
        """Filter by update date after."""
        self._filter["updatedAt"] = {"gte": date}
        return self

    def started(self, is_started: bool = True) -> IssueFilterBuilder:
        """Filter by whether work has started."""
        if is_started:
            self._filter["startedAt"] = {"null": False}
        else:
            self._filter["startedAt"] = {"null": True}
        return self

    def completed(self, is_completed: bool = True) -> IssueFilterBuilder:
        """Filter by whether issue is completed."""
        if is_completed:
            self._filter["completedAt"] = {"null": False}
        else:
            self._filter["completedAt"] = {"null": True}
        return self

    def canceled(self, is_canceled: bool = True) -> IssueFilterBuilder:
        """Filter by whether issue is canceled."""
        if is_canceled:
            self._filter["canceledAt"] = {"null": False}
        else:
            self._filter["canceledAt"] = {"null": True}
        return self

    def sla_breached(self, is_breached: bool = True) -> IssueFilterBuilder:
        """Filter by SLA breach status."""
        if is_breached:
            self._filter["slaBreachesAt"] = {"lte": "now()"}
        return self

    def search_query(self, query: str) -> IssueFilterBuilder:
        """Add a text search query."""
        self._filter["searchableContent"] = {"contains": query}
        return self

    def build(self) -> dict[str, Any]:
        """Build the filter object."""
        return self._filter


class ProjectFilterBuilder:
    """Builder for ProjectFilter input type."""

    def __init__(self):
        """Initialize the filter builder."""
        self._filter: dict[str, Any] = {}

    def team(self, team_id: str) -> ProjectFilterBuilder:
        """Filter by team ID."""
        self._filter["team"] = {"id": {"eq": team_id}}
        return self

    def state(self, state: str) -> ProjectFilterBuilder:
        """Filter by project state."""
        self._filter["state"] = {"eq": state}
        return self

    def states(self, states: list[str]) -> ProjectFilterBuilder:
        """Filter by multiple project states."""
        self._filter["state"] = {"in": states}
        return self

    def lead(self, user_id: str) -> ProjectFilterBuilder:
        """Filter by project lead."""
        self._filter["lead"] = {"id": {"eq": user_id}}
        return self

    def has_milestone(self, milestone_id: str) -> ProjectFilterBuilder:
        """Filter by having a specific milestone."""
        self._filter["milestones"] = {"some": {"id": {"eq": milestone_id}}}
        return self

    def search_query(self, query: str) -> ProjectFilterBuilder:
        """Add a text search query."""
        self._filter["searchableContent"] = {"contains": query}
        return self

    def build(self) -> dict[str, Any]:
        """Build the filter object."""
        return self._filter


# Helper function to build dynamic issue queries
def build_issue_query(
    fields: list[str] | None = None,
    *,
    include_relations: bool = False,
    include_comments: bool = False,
    include_attachments: bool = False,
) -> str:
    """Build a custom issue query with specified fields."""
    builder = QueryBuilder()

    # Always include basic fields
    basic_fields = ["id", "identifier", "title", "url", "createdAt", "updatedAt"]
    builder.add_fields(*basic_fields)

    # Add requested fields
    if fields:
        builder.add_fields(*fields)

    # Add relations if requested
    if include_relations:
        builder.add_object("assignee", ["id", "name", "displayName", "email"])
        builder.add_object("creator", ["id", "name", "displayName", "email"])
        builder.add_object("state", ["id", "name", "type", "color"])
        builder.add_object("team", ["id", "key", "name"])
        builder.add_connection("labels", ["id", "name", "color"])

    # Add comments if requested
    if include_comments:
        builder.add_connection(
            "comments",
            ["id", "body", "createdAt", "user { id name displayName }"],
            args={"first": 10},
        )

    # Add attachments if requested
    if include_attachments:
        builder.add_connection(
            "attachments",
            ["id", "url", "title", "subtitle", "createdAt"],
            args={"first": 10},
        )

    return builder.build()
