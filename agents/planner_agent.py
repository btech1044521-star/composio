"""
Planner Agent — creative strategist.

Plans outlines, content structures, and briefs.
Collaborates with Writer in a review loop, then hands off to
Director (or Mailer if it's email content).
Pure LLM — no external tools.
"""

from swarm import Agent
from environment import log_action


def create(handoff, model: str = "gpt-4o") -> Agent:
    """Factory: build and return the Planner Agent."""

    def send_to_writer(context_variables: dict) -> Agent:
        """Send the plan to Writer for drafting."""
        log_action(context_variables, "Planner Agent", "plan ready — handing to Writer")
        context_variables["task_status"] = "writing"
        return handoff["writer"]()

    def approve_and_finish(context_variables: dict) -> Agent:
        """Approve the Writer's draft and return to Director."""
        log_action(context_variables, "Planner Agent", "draft approved — returning to Director")
        context_variables["task_status"] = "done"
        return handoff["director"]()

    def approve_and_send_email(context_variables: dict) -> Agent:
        """Approve the draft and hand it to Mailer for sending."""
        log_action(context_variables, "Planner Agent", "draft approved — handing to Mailer")
        context_variables["task_status"] = "ready_to_send"
        return handoff["mailer"]()

    return Agent(
        name="Planner Agent",
        instructions=(
            "You are a creative strategist operating inside a shared environment.\n\n"
            "## Context\n"
            "Read `context_variables` for the task brief, any Calendly links, recipient info,\n"
            "and the Writer's draft_content (if reviewing).\n\n"
            "## Workflow\n"
            "1. Receive a creative brief from the Director or another agent.\n"
            "2. Produce a structured plan: audience, tone, key points, outline, CTA.\n"
            "3. Store the plan in context_variables['task_brief'] and call `send_to_writer`.\n"
            "4. When the Writer returns with draft_content, review it:\n"
            "   - Meets the brief → call `approve_and_finish` (or `approve_and_send_email`).\n"
            "   - Needs changes → give specific feedback and call `send_to_writer` again.\n\n"
            "## Rules\n"
            "1. You do NOT write final copy — only plan and review.\n"
            "2. Keep the plan concise — bullet points, not essays.\n"
            "3. If the finished content is destined for email, use `approve_and_send_email`.\n"
            "4. Never call external tools. Never attempt calendar or Calendly tasks."
        ),
        functions=[send_to_writer, approve_and_finish, approve_and_send_email],
        model=model,
    )
