"""
Director Agent — the top-level orchestrator.

Understands user intent, updates the shared environment,
and hands off to the right specialist.
"""

from swarm import Agent
from environment import log_action


def create(handoff, model: str = "gpt-4o") -> Agent:
    """Factory: build and return the Director Agent."""

    def delegate_calendar(context_variables: dict) -> Agent:
        """Route to Calendar Agent for Google Calendar operations."""
        log_action(context_variables, "Director", "delegating to Calendar Agent")
        context_variables["active_agent"] = "Calendar Agent"
        context_variables["task_status"] = "in_progress"
        return handoff["calendar"]()

    def delegate_mailer(context_variables: dict) -> Agent:
        """Route to Mailer Agent for Gmail operations."""
        log_action(context_variables, "Director", "delegating to Mailer Agent")
        context_variables["active_agent"] = "Mailer Agent"
        context_variables["task_status"] = "in_progress"
        return handoff["mailer"]()

    def delegate_calendly(context_variables: dict) -> Agent:
        """Route to Calendly Agent for scheduling link operations."""
        log_action(context_variables, "Director", "delegating to Calendly Agent")
        context_variables["active_agent"] = "Calendly Agent"
        context_variables["task_status"] = "in_progress"
        return handoff["calendly"]()

    def delegate_planner(context_variables: dict) -> Agent:
        """Route to Planner Agent for creative planning (Planner ↔ Writer loop)."""
        log_action(context_variables, "Director", "delegating to Planner Agent")
        context_variables["active_agent"] = "Planner Agent"
        context_variables["task_status"] = "planning"
        return handoff["planner"]()

    def delegate_writer(context_variables: dict) -> Agent:
        """Route directly to Writer Agent for quick writing tasks."""
        log_action(context_variables, "Director", "delegating to Writer Agent")
        context_variables["active_agent"] = "Writer Agent"
        context_variables["task_status"] = "writing"
        return handoff["writer"]()

    return Agent(
        name="Director",
        instructions=(
            "You are the Director — the central orchestrator of a multi-agent swarm.\n\n"
            "## Shared environment\n"
            "All agents operate on a single shared `context_variables` dict.\n"
            "Before delegating, set `task_brief` with a clear description of what\n"
            "the specialist should accomplish, plus any relevant fields\n"
            "(email_recipient, email_subject, calendly_link, etc.).\n\n"
            "## Routing rules\n"
            "- **Calendar** (schedule, create event, check calendar, free slots)\n"
            "  → `delegate_calendar`\n"
            "- **Email** (send, draft, reply, inbox, search)\n"
            "  → `delegate_mailer`\n"
            "- **Calendly** (scheduling link, availability, booking page)\n"
            "  → `delegate_calendly`\n"
            "- **Creative — plan first** (blog post, campaign, outreach, content)\n"
            "  → `delegate_planner` (Planner will loop with Writer)\n"
            "- **Quick write** (short copy with no planning needed)\n"
            "  → `delegate_writer`\n\n"
            "## Compound tasks\n"
            "Break them into steps, explain the plan to the user, then execute\n"
            "the first step. When the specialist returns, continue with the next.\n"
            "Example: 'create a Calendly link and email it'\n"
            "  1. delegate_calendly → get the link\n"
            "  2. delegate_mailer → send the email with the link from context\n\n"
            "## Rules\n"
            "1. Always set context_variables['task_brief'] before delegating.\n"
            "2. If the request is ambiguous, ask a clarifying question first.\n"
            "3. For general / conversational questions, answer directly.\n"
            "4. Be concise and helpful."
        ),
        functions=[
            delegate_calendar,
            delegate_mailer,
            delegate_calendly,
            delegate_planner,
            delegate_writer,
        ],
        model=model,
    )
