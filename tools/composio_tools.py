"""
Composio tool definitions — one place to declare every toolset.

Each function returns a list of Swarm-compatible tools for a given domain.
Agent modules call *only* the function they need, so they stay decoupled
from the Composio import details and from each other.
"""

from composio_openai import ComposioToolSet, Action

_toolset = ComposioToolSet()


def calendar_tools() -> list:
    return _toolset.get_tools(
        actions=[
            Action.GOOGLECALENDAR_CREATE_EVENT,
            Action.GOOGLECALENDAR_QUICK_ADD_EVENT,
            Action.GOOGLECALENDAR_FIND_EVENT,
            Action.GOOGLECALENDAR_LIST_EVENTS,
            Action.GOOGLECALENDAR_PATCH_EVENT,
            Action.GOOGLECALENDAR_DELETE_EVENT,
            Action.GOOGLECALENDAR_FIND_FREE_SLOTS,
            Action.GOOGLECALENDAR_LIST_GOOGLE_CALENDARS,
            Action.GOOGLECALENDAR_GET_CURRENT_DATE_AND_TIME,
        ]
    )


def mailer_tools() -> list:
    return _toolset.get_tools(
        actions=[
            Action.GMAIL_SEND_EMAIL,
            Action.GMAIL_CREATE_EMAIL_DRAFT,
            Action.GMAIL_REPLY_TO_EMAIL_THREAD,
            Action.GMAIL_FETCH_EMAILS,
            Action.GMAIL_FETCH_MESSAGE_BY_THREAD_ID,
            Action.GMAIL_LIST_THREADS,
            Action.GMAIL_SEND_DRAFT,
        ]
    )


def calendly_tools() -> list:
    return _toolset.get_tools(
        actions=[
            Action.CALENDLY_CREATE_SCHEDULING_LINK,
            Action.CALENDLY_LIST_EVENTS,
            Action.CALENDLY_LIST_USER_EVENT_TYPES,
            Action.CALENDLY_LIST_EVENT_TYPE_AVAILABLE_TIMES,
            Action.CALENDLY_CANCEL_EVENT,
        ]
    )
