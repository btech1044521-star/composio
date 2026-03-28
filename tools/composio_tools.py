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

# Initialize Composio with LangGraph provider
_composio = Composio(provider=LanggraphProvider())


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

