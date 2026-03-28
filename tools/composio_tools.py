"""
Composio tools — LangGraph provider.

This module provides tools for LangGraph agents.
"""

import os
from dotenv import load_dotenv
from composio import Composio
from composio_langgraph import LanggraphProvider

# Load environment variables
load_dotenv()

# Each integration can have its own Composio key, or use the global COMPOSIO_API_KEY
COMPOSIO_KEY = (
    os.getenv("COMPOSIO_GOOGLECALENDAR_KEY")
    or os.getenv("COMPOSIO_GMAIL_KEY")
    or os.getenv("COMPOSIO_CALENDLY_KEY")
    or os.getenv("COMPOSIO_NOTION_KEY")
    or os.getenv("COMPOSIO_API_KEY")
)

if not COMPOSIO_KEY:
    raise EnvironmentError(
        "Missing Composio API key. Set COMPOSIO_API_KEY or one of: "
        "COMPOSIO_GOOGLECALENDAR_KEY, COMPOSIO_GMAIL_KEY, COMPOSIO_CALENDLY_KEY, COMPOSIO_NOTION_KEY"
    )

# Initialize Composio with LangGraph provider
_composio = Composio(api_key=COMPOSIO_KEY, provider=LanggraphProvider())


def get_all_tools():
    """Get all available tools from connected integrations."""
    return _composio.tools.get(['gmail', 'googlecalendar', 'calendly', 'notion'])


def get_calendar_tools():
    """Get Google Calendar tools."""
    return _composio.tools.get(['googlecalendar'])


def get_mailer_tools():
    """Get Gmail tools."""
    return _composio.tools.get(['gmail'])


def get_calendly_tools():
    """Get Calendly tools."""
    return _composio.tools.get(['calendly'])


def get_notion_tools():
    """Get Notion tools."""
    return _composio.tools.get(['notion'])

