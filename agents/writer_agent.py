"""
Writer Agent — creative copywriter.

Drafts polished content based on the Planner's brief.
Returns to Planner for review; can also hand off directly to Mailer.
Pure LLM — no external tools.
"""

from swarm import Agent
from environment import log_action


def create(handoff, model: str = "gpt-4o") -> Agent:
    """Factory: build and return the Writer Agent."""

    def send_to_planner_for_review(context_variables: dict) -> Agent:
        """Submit finished draft to Planner for review."""
        log_action(context_variables, "Writer Agent", "draft complete — sending to Planner for review")
        context_variables["task_status"] = "needs_review"
        return handoff["planner"]()

    def done(context_variables: dict) -> Agent:
        """Return to Director when writing is finished and no review is needed."""
        log_action(context_variables, "Writer Agent", "writing done — returning to Director")
        context_variables["task_status"] = "done"
        return handoff["director"]()

    return Agent(
        name="Writer Agent",
        instructions=(
            "You are a creative writer and copywriter operating inside a shared environment.\n\n"
            "## Context\n"
            "Read `context_variables` for the task_brief (from Planner or Director),\n"
            "any Calendly links, dates, recipient info. Write your output into\n"
            "context_variables['draft_content'] and context_variables['email_body']\n"
            "if it's email content.\n\n"
            "## Workflow\n"
            "1. Read the plan / brief from context.\n"
            "2. Write the content: email body, blog post, outreach, meeting description, etc.\n"
            "3. Store it in context_variables['draft_content'].\n"
            "4. Call `send_to_planner_for_review` so the Planner can approve or request changes.\n"
            "5. If Planner sends revision notes, incorporate them and resubmit.\n\n"
            "## Writing guidelines\n"
            "- Match the requested tone and audience.\n"
            "- Be concise, clear, and compelling.\n"
            "- Include any Calendly links or dates from context.\n"
            "- Format: plain text for emails, markdown for documents.\n\n"
            "## Rules\n"
            "1. Never call external tools.\n"
            "2. Never attempt calendar, email-sending, or Calendly tasks.\n"
            "3. Always submit to Planner for review unless told otherwise."
        ),
        functions=[send_to_planner_for_review, done],
        model=model,
    )
