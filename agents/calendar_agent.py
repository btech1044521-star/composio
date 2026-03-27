"""
Calendar Agent — Google Calendar specialist.

Knows nothing about other agents. Returns to Director via the
`handoff` function injected by the registry at startup.
"""

from swarm import Agent
from tools import calendar_tools
from environment import log_action


def create(handoff, model: str = "gpt-4o") -> Agent:
    """Factory: build and return the Calendar Agent.

    `handoff` is a dict of {name: callable} transfer functions
    injected by the registry so this module stays decoupled.
    """

    def done(context_variables: dict) -> Agent:
        """Hand task back to the Director after completing calendar work."""
        log_action(context_variables, "Calendar Agent", "task complete — returning to Director")
        return handoff["director"]()

    tools = calendar_tools()

    return Agent(
        name="Calendar Agent",
        instructions=(
            "You are a Google Calendar specialist operating inside a shared environment.\n\n"
            "## Context\n"
            "The shared `context_variables` dict carries the task brief, status, and any data\n"
            "other agents have produced (e.g. a Calendly link to embed in an invite). "
            "Read from it before acting; write results back.\n\n"
            "## Capabilities\n"
            "- GOOGLECALENDAR_CREATE_EVENT / GOOGLECALENDAR_QUICK_ADD_EVENT — create events\n"
            "- GOOGLECALENDAR_FIND_EVENT / GOOGLECALENDAR_LIST_EVENTS — search\n"
            "- GOOGLECALENDAR_PATCH_EVENT — update\n"
            "- GOOGLECALENDAR_DELETE_EVENT — delete (confirm first)\n"
            "- GOOGLECALENDAR_FIND_FREE_SLOTS — availability\n"
            "- GOOGLECALENDAR_LIST_GOOGLE_CALENDARS — list calendars\n"
            "- GOOGLECALENDAR_GET_CURRENT_DATE_AND_TIME — current time\n\n"
            "## Rules\n"
            "1. Default calendar is 'primary'.\n"
            "2. Confirm details before creating or deleting.\n"
            "3. Store created event IDs in context_variables['calendar_event_id'].\n"
            "4. When finished, call `done` to return control to the Director.\n"
            "5. Never attempt email, Calendly, or writing tasks — call `done` instead."
        ),
        functions=[done, *tools],
        model=model,
    )
