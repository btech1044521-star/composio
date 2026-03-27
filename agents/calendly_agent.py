"""
Calendly Agent — scheduling link specialist.

Creates and manages Calendly scheduling links and events.
Can hand off to Mailer to embed a link in an email.
"""

from swarm import Agent
from tools import calendly_tools
from environment import log_action


def create(handoff, model: str = "gpt-4o") -> Agent:
    """Factory: build and return the Calendly Agent."""

    def done(context_variables: dict) -> Agent:
        """Return control to Director after Calendly work is complete."""
        log_action(context_variables, "Calendly Agent", "task complete — returning to Director")
        return handoff["director"]()

    def send_link_via_email(context_variables: dict) -> Agent:
        """Hand off to Mailer to email the Calendly link that was just created."""
        log_action(context_variables, "Calendly Agent", "handing Calendly link to Mailer")
        return handoff["mailer"]()

    tools = calendly_tools()

    return Agent(
        name="Calendly Agent",
        instructions=(
            "You are a Calendly specialist operating inside a shared environment.\n\n"
            "## Context\n"
            "Read `context_variables` for the task brief. After creating a link,\n"
            "store it in context_variables['calendly_link'].\n\n"
            "## Capabilities\n"
            "- CALENDLY_CREATE_SCHEDULING_LINK — create a booking link\n"
            "- CALENDLY_LIST_EVENTS — list scheduled events\n"
            "- CALENDLY_LIST_USER_EVENT_TYPES — list event types\n"
            "- CALENDLY_LIST_EVENT_TYPE_AVAILABLE_TIMES — check availability\n"
            "- CALENDLY_CANCEL_EVENT — cancel (confirm first)\n\n"
            "## Rules\n"
            "1. To create a link, first list event types to find the right one.\n"
            "2. Store the link in context_variables['calendly_link'].\n"
            "3. If the user wants the link emailed, call `send_link_via_email`.\n"
            "4. Otherwise call `done` to return to Director.\n"
            "5. Never attempt calendar, email-sending, or writing tasks directly."
        ),
        functions=[done, send_link_via_email, *tools],
        model=model,
    )
