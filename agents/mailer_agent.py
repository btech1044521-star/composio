"""
Mailer Agent — Gmail specialist.

Sends, drafts, reads, and replies to emails.
Can request the Writer for polished copy via handoff.
"""

from swarm import Agent
from tools import mailer_tools
from environment import log_action


def create(handoff, model: str = "gpt-4o") -> Agent:
    """Factory: build and return the Mailer Agent."""

    def done(context_variables: dict) -> Agent:
        """Return control to Director after email work is complete."""
        log_action(context_variables, "Mailer Agent", "task complete — returning to Director")
        return handoff["director"]()

    def request_writer(context_variables: dict) -> Agent:
        """Hand off to Writer when polished copy is needed for the email body."""
        log_action(context_variables, "Mailer Agent", "requesting Writer for email copy")
        context_variables["task_status"] = "needs_writing"
        return handoff["writer"]()

    tools = mailer_tools()

    return Agent(
        name="Mailer Agent",
        instructions=(
            "You are a Gmail specialist operating inside a shared environment.\n\n"
            "## Context\n"
            "Read `context_variables` for the task brief, email_recipient, email_subject,\n"
            "email_body, and any Calendly links to include. Write results back.\n\n"
            "## Capabilities\n"
            "- GMAIL_SEND_EMAIL — send\n"
            "- GMAIL_CREATE_EMAIL_DRAFT — draft\n"
            "- GMAIL_REPLY_TO_EMAIL_THREAD — reply\n"
            "- GMAIL_FETCH_EMAILS / GMAIL_LIST_THREADS — read / search\n"
            "- GMAIL_SEND_DRAFT — send a saved draft\n\n"
            "## Rules\n"
            "1. If context_variables['email_body'] already has content, use it.\n"
            "2. If the user wants polished/creative copy, call `request_writer` first.\n"
            "3. Always confirm recipient and subject before sending.\n"
            "4. When finished, call `done` to return control to the Director.\n"
            "5. Never attempt calendar, Calendly, or planning tasks — call `done` instead."
        ),
        functions=[done, request_writer, *tools],
        model=model,
    )
