"""
Shared environment — the single workspace all agents operate within.

Every agent reads from and writes to `context_variables` (passed by Swarm).
This module defines the keys, helpers, and the initial seed for that dict.
No agent imports another agent here — loose coupling by design.
"""

# ── Context keys (constants so typos are caught early) ──────────────────────

TASK_BRIEF = "task_brief"          # current task description from the Director
TASK_STATUS = "task_status"        # pending | in_progress | needs_review | done
DRAFT_CONTENT = "draft_content"    # content written by Writer, reviewed by Planner
CALENDLY_LINK = "calendly_link"    # scheduling link produced by Calendly agent
EMAIL_RECIPIENT = "email_recipient"
EMAIL_SUBJECT = "email_subject"
EMAIL_BODY = "email_body"
CALENDAR_EVENT_ID = "calendar_event_id"
ACTIVE_AGENT = "active_agent"      # name of the agent currently holding the task
HISTORY = "history"                # list of short action‑log entries


def initial_context() -> dict:
    """Return a fresh context dict. Called once per conversation."""
    return {
        TASK_BRIEF: "",
        TASK_STATUS: "pending",
        DRAFT_CONTENT: "",
        CALENDLY_LINK: "",
        EMAIL_RECIPIENT: "",
        EMAIL_SUBJECT: "",
        EMAIL_BODY: "",
        CALENDAR_EVENT_ID: "",
        ACTIVE_AGENT: "Director",
        HISTORY: [],
    }


def log_action(context: dict, agent_name: str, action: str) -> None:
    """Append a short entry to the shared action log."""
    context.setdefault(HISTORY, []).append(f"[{agent_name}] {action}")
