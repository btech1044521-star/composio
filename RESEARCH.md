# Composio + OpenAI Swarm: Multi-Agent Calendar System Research

## 1. Package Installation

```bash
# Core Composio package with OpenAI integration
pip install composio-openai

# OpenAI Swarm (experimental, educational framework)
pip install git+https://github.com/openai/swarm.git

# OpenAI SDK (installed as dependency of composio-openai, but explicit is good)
pip install openai
```

### Package breakdown:
| Package | Purpose |
|---------|---------|
| `composio-openai` | Composio's OpenAI plugin — provides `ComposioToolSet` for OpenAI-based agents. Installs `composio-core` as a dependency. |
| `composio-core` | Core Composio SDK — provides `Action`, `App`, `Composio` client, entity management, etc. Installed automatically with `composio-openai`. |
| `openai` | OpenAI Python SDK — dependency of both Composio and Swarm. |
| `swarm` | OpenAI's experimental multi-agent orchestration framework (installed from GitHub). |

> **Note:** OpenAI has announced that Swarm is now replaced by the **OpenAI Agents SDK** (`openai-agents-python`) for production use. Swarm remains an educational/experimental resource. For production systems, consider migrating to the Agents SDK.

---

## 2. Composio SDK Structure & Imports

### Core imports:
```python
# From the OpenAI plugin package
from composio_openai import ComposioToolSet, Action, App

# Alternative: import Action from the core package
from composio import Action, App, Composio

# For Swarm
from swarm import Swarm, Agent
```

### Key classes:

#### `ComposioToolSet`
The main class for getting tools formatted for OpenAI function calling.

```python
from composio_openai import ComposioToolSet, Action

# Initialize the toolset (uses COMPOSIO_API_KEY env var, or pass api_key=)
toolset = ComposioToolSet()

# Alternative: pass API key explicitly
toolset = ComposioToolSet(api_key="your-composio-api-key")

# You can also specify an entity_id for multi-user setups
toolset = ComposioToolSet(entity_id="user-123")
```

#### Getting tools for specific actions:
```python
# Get tools for specific actions (returns OpenAI-formatted tool schemas)
tools = toolset.get_tools(actions=[
    Action.GOOGLECALENDAR_CREATE_EVENT,
    Action.GOOGLECALENDAR_FIND_EVENT,
    Action.GOOGLECALENDAR_LIST_EVENTS,
])

# Get ALL tools for an app
tools = toolset.get_tools(apps=[App.GOOGLECALENDAR])
```

#### Executing tool calls:
```python
# After an OpenAI response with tool_calls, execute them:
result = toolset.handle_tool_calls(response)
```

### Environment variables:
```bash
export COMPOSIO_API_KEY="your-composio-api-key"
export OPENAI_API_KEY="your-openai-api-key"
```

---

## 3. Google Calendar Actions Available in Composio

Based on the Composio Google Calendar toolkit page, the following tools/actions are available:

### Event Management
| Action Enum Name | Description |
|-----------------|-------------|
| `GOOGLECALENDAR_CREATE_EVENT` | Creates an event on a Google Calendar. Needs RFC3339 UTC start/end times (end after start) and write access. |
| `GOOGLECALENDAR_DELETE_EVENT` | Deletes a specified event by `event_id` from a Google Calendar. Idempotent; raises 404 if not found. |
| `GOOGLECALENDAR_FIND_EVENT` | Finds events using text query, time ranges, event types. Ensure `timeMin` is not after `timeMax`. |
| `GOOGLECALENDAR_LIST_EVENTS` | Returns events on the specified calendar. |
| `GOOGLECALENDAR_MOVE_EVENT` | Moves an event to another calendar. |
| `GOOGLECALENDAR_QUICK_ADD_EVENT` | Parses natural language text to quickly create a basic event with title, date, and time. |
| `GOOGLECALENDAR_PATCH_EVENT` | Partially updates fields of an existing event using patch semantics. |
| `GOOGLECALENDAR_UPDATE_EVENT` | Full PUT replacement of an existing event — provide all desired fields. |
| `GOOGLECALENDAR_GET_EVENT_INSTANCES` | Returns instances of a specified recurring event. |
| `GOOGLECALENDAR_WATCH_EVENTS` | Watch for changes to events resources. |
| `GOOGLECALENDAR_SYNC_EVENTS` | Synchronizes calendar events (full sync or incremental sync). |
| `GOOGLECALENDAR_REMOVE_ATTENDEE_FROM_EVENT` | Removes an attendee from a specified event. |

### Calendar Management
| Action Enum Name | Description |
|-----------------|-------------|
| `GOOGLECALENDAR_CREATE_A_CALENDAR` | Creates a new, empty Google Calendar with the specified title (summary). |
| `GOOGLECALENDAR_DELETE_CALENDAR` | Deletes a secondary calendar. |
| `GOOGLECALENDAR_UPDATE_CALENDAR` | Updates metadata for a calendar. |
| `GOOGLECALENDAR_PATCH_CALENDAR` | Partially updates an existing calendar. `summary` is mandatory. |
| `GOOGLECALENDAR_CLEAR_CALENDAR` | Clears a primary calendar (removes all events). |
| `GOOGLECALENDAR_GET_GOOGLE_CALENDAR` | Retrieves a specific Google Calendar by `calendar_id`. |
| `GOOGLECALENDAR_LIST_GOOGLE_CALENDARS` | Retrieves calendars from the user's Google Calendar list, with pagination and filtering options. |
| `GOOGLECALENDAR_INSERT_CALENDAR_INTO_LIST` | Inserts an existing calendar into the user's calendar list. |
| `GOOGLECALENDAR_UPDATE_CALENDAR_LIST_ENTRY` | Updates an existing entry on the user's calendar list. |

### Availability & Free/Busy
| Action Enum Name | Description |
|-----------------|-------------|
| `GOOGLECALENDAR_FIND_FREE_SLOTS` | Finds free/busy time slots in Google Calendars for specified calendars within a defined time range. |
| `GOOGLECALENDAR_QUERY_FREE_BUSY_INFORMATION` | Returns free/busy information for a set of calendars. |

### Utility
| Action Enum Name | Description |
|-----------------|-------------|
| `GOOGLECALENDAR_GET_CURRENT_DATE_AND_TIME` | Gets the current date and time, allowing for a specific timezone offset. |
| `GOOGLECALENDAR_LIST_ACL_RULES` | Retrieves access control rules (ACLs) for a specified calendar. |
| `GOOGLECALENDAR_UPDATE_ACL_RULE` | Updates an access control rule for a specified calendar. |
| `GOOGLECALENDAR_LIST_SETTINGS` | Returns all user settings for the authenticated user. |
| `GOOGLECALENDAR_WATCH_SETTINGS` | Watch for changes to settings resources. |

> **Important:** The exact enum names follow the pattern `GOOGLECALENDAR_<ACTION_NAME>`. You use them as `Action.GOOGLECALENDAR_CREATE_EVENT`, etc. If the exact enum name differs slightly from what's listed, you can also pass action names as strings: `actions=["GOOGLECALENDAR_CREATE_EVENT"]`.

---

## 4. OpenAI Swarm Framework

### Core Concepts

Swarm uses two primitive abstractions: **Agents** and **Handoffs**.

### Agent Class
```python
from swarm import Agent

agent = Agent(
    name="Calendar Agent",              # str: Name of the agent
    model="gpt-4o",                     # str: Model to use (default: "gpt-4o")
    instructions="You are a helpful calendar assistant.",  # str or callable
    functions=[list_of_functions],       # List: Python functions the agent can call
    tool_choice=None,                   # str: Optional tool choice constraint
)
```

**Agent Fields:**
| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `name` | `str` | `"Agent"` | Name of the agent |
| `model` | `str` | `"gpt-4o"` | Model to use |
| `instructions` | `str` or `func() -> str` | `"You are a helpful agent."` | System prompt; can be dynamic via callable |
| `functions` | `List` | `[]` | Python functions the agent can call |
| `tool_choice` | `str` | `None` | Tool choice constraint |

### Dynamic Instructions
```python
def instructions(context_variables):
    user_name = context_variables["user_name"]
    return f"Help the user, {user_name}, manage their calendar."

agent = Agent(
    name="Calendar Agent",
    instructions=instructions,
)
```

### Swarm Client
```python
from swarm import Swarm

client = Swarm()  # Internally creates an OpenAI client

response = client.run(
    agent=calendar_agent,
    messages=[{"role": "user", "content": "Show my events for today"}],
    context_variables={"user_name": "John", "timezone": "UTC"},
    max_turns=10,
    debug=True,
)

# Response fields:
print(response.messages[-1]["content"])  # Latest message
print(response.agent.name)              # Last agent that handled the conversation
print(response.context_variables)       # Updated context variables
```

**`client.run()` Arguments:**
| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `agent` | `Agent` | *required* | Initial agent to call |
| `messages` | `List` | *required* | Chat messages |
| `context_variables` | `dict` | `{}` | Additional context available to functions |
| `max_turns` | `int` | `float("inf")` | Max conversational turns |
| `model_override` | `str` | `None` | Override model for all agents |
| `execute_tools` | `bool` | `True` | If False, returns tool_calls without executing |
| `stream` | `bool` | `False` | Enable streaming |
| `debug` | `bool` | `False` | Enable debug logging |

### Handoffs Between Agents
An agent hands off to another agent by returning it from a function:

```python
scheduler_agent = Agent(name="Scheduler Agent", ...)
lookup_agent = Agent(name="Lookup Agent", ...)

def transfer_to_scheduler():
    """Transfer the conversation to the Scheduler Agent for creating/modifying events."""
    return scheduler_agent

def transfer_to_lookup():
    """Transfer the conversation to the Lookup Agent for finding events and checking availability."""
    return lookup_agent

# Triage agent decides which specialist to hand off to
triage_agent = Agent(
    name="Triage Agent",
    instructions="You are a triage agent. Route calendar requests to the appropriate specialist.",
    functions=[transfer_to_scheduler, transfer_to_lookup],
)
```

### Functions in Swarm
- Functions can return `str` (returned as tool result)
- Functions can return an `Agent` (triggers handoff)
- Functions can return a `Result` object (for value + agent + context_variables updates)
- Functions with a `context_variables` parameter automatically receive the context
- Docstrings become the function `description` in the schema
- Type hints map to parameter types; no default = required

```python
from swarm import Result

def update_and_transfer(context_variables):
    return Result(
        value="Transferring to scheduler...",
        agent=scheduler_agent,
        context_variables={"department": "scheduling"}
    )
```

---

## 5. Composio + Swarm Integration Pattern

### How Composio tools work with Swarm

Composio's `ComposioToolSet.get_tools()` returns tools in OpenAI function-calling format. However, **Swarm expects raw Python functions, not OpenAI tool schemas**. So the integration requires converting Composio tools to Swarm-compatible functions.

### Approach 1: Use `ComposioToolSet` with `handle_tool_calls` (manual loop)

You'd need to intercept Swarm's execution or manually invoke the tools. This is more complex.

### Approach 2: Create wrapper functions that call `toolset.execute_action()`

```python
from composio_openai import ComposioToolSet, Action

toolset = ComposioToolSet()

def create_calendar_event(title: str, start_time: str, end_time: str, description: str = "", calendar_id: str = "primary"):
    """Create a calendar event with the given details.
    
    Args:
        title: The title/summary of the event
        start_time: Start time in RFC3339 format (e.g., 2024-01-15T09:00:00Z)
        end_time: End time in RFC3339 format (e.g., 2024-01-15T10:00:00Z)
        description: Optional description for the event
        calendar_id: Calendar ID (default: primary)
    """
    result = toolset.execute_action(
        action=Action.GOOGLECALENDAR_CREATE_EVENT,
        params={
            "summary": title,
            "start": {"dateTime": start_time},
            "end": {"dateTime": end_time},
            "description": description,
            "calendarId": calendar_id,
        }
    )
    return str(result)

def find_events(query: str, time_min: str = "", time_max: str = ""):
    """Find events matching a search query.
    
    Args:
        query: Text to search for in events
        time_min: Minimum time bound in RFC3339 format
        time_max: Maximum time bound in RFC3339 format
    """
    params = {"q": query, "calendarId": "primary"}
    if time_min:
        params["timeMin"] = time_min
    if time_max:
        params["timeMax"] = time_max
    result = toolset.execute_action(
        action=Action.GOOGLECALENDAR_FIND_EVENT,
        params=params,
    )
    return str(result)
```

### Approach 3: Direct Composio tool schema injection (advanced)

Some community examples register Composio tools directly with Swarm agents. The pattern:

```python
from composio_openai import ComposioToolSet, Action
from swarm import Swarm, Agent

toolset = ComposioToolSet()

# Get tools formatted for OpenAI
calendar_tools = toolset.get_tools(actions=[
    Action.GOOGLECALENDAR_CREATE_EVENT,
    Action.GOOGLECALENDAR_FIND_EVENT,
    Action.GOOGLECALENDAR_LIST_EVENTS,
    Action.GOOGLECALENDAR_FIND_FREE_SLOTS,
])

# NOTE: Swarm's Agent.functions expects Python callables, not OpenAI tool dicts.
# You may need to bridge this gap depending on the version of composio_openai.
# Some versions of composio_openai provide a `get_actions()` method that returns
# callables compatible with Swarm.
```

---

## 6. Complete Example: Calendar Multi-Agent Swarm

```python
import os
from swarm import Swarm, Agent
from composio_openai import ComposioToolSet, Action

# --- Setup ---
os.environ["COMPOSIO_API_KEY"] = "your-composio-api-key"
os.environ["OPENAI_API_KEY"] = "your-openai-api-key"

toolset = ComposioToolSet()

# --- Wrapper functions for Composio actions ---

def create_event(title: str, start_time: str, end_time: str, description: str = "", calendar_id: str = "primary"):
    """Create a new Google Calendar event.
    
    Args:
        title: Event title/summary
        start_time: Start time in RFC3339 UTC (e.g., 2024-03-15T09:00:00Z)
        end_time: End time in RFC3339 UTC (e.g., 2024-03-15T10:00:00Z)
        description: Event description
        calendar_id: Calendar ID, default 'primary'
    """
    result = toolset.execute_action(
        action=Action.GOOGLECALENDAR_CREATE_EVENT,
        params={
            "summary": title,
            "start": {"dateTime": start_time},
            "end": {"dateTime": end_time},
            "description": description,
            "calendarId": calendar_id,
        },
    )
    return str(result)

def find_events(query: str, time_min: str = "", time_max: str = "", calendar_id: str = "primary"):
    """Find events matching a text query within a time range.
    
    Args:
        query: Search text
        time_min: Minimum time in RFC3339 format
        time_max: Maximum time in RFC3339 format
        calendar_id: Calendar ID, default 'primary'
    """
    params = {"q": query, "calendarId": calendar_id}
    if time_min:
        params["timeMin"] = time_min
    if time_max:
        params["timeMax"] = time_max
    result = toolset.execute_action(
        action=Action.GOOGLECALENDAR_FIND_EVENT,
        params=params,
    )
    return str(result)

def list_events(calendar_id: str = "primary", time_min: str = "", time_max: str = ""):
    """List events on a calendar within a time range.
    
    Args:
        calendar_id: Calendar ID, default 'primary'
        time_min: Start of time range in RFC3339 format
        time_max: End of time range in RFC3339 format
    """
    params = {"calendarId": calendar_id}
    if time_min:
        params["timeMin"] = time_min
    if time_max:
        params["timeMax"] = time_max
    result = toolset.execute_action(
        action=Action.GOOGLECALENDAR_LIST_EVENTS,
        params=params,
    )
    return str(result)

def find_free_slots(time_min: str, time_max: str, calendar_id: str = "primary"):
    """Find free/busy time slots in a calendar.
    
    Args:
        time_min: Start of range in RFC3339 format
        time_max: End of range in RFC3339 format
        calendar_id: Calendar ID, default 'primary'
    """
    result = toolset.execute_action(
        action=Action.GOOGLECALENDAR_FIND_FREE_SLOTS,
        params={
            "timeMin": time_min,
            "timeMax": time_max,
            "calendarId": calendar_id,
        },
    )
    return str(result)

def delete_event(event_id: str, calendar_id: str = "primary"):
    """Delete a calendar event.
    
    Args:
        event_id: The ID of the event to delete
        calendar_id: Calendar ID, default 'primary'
    """
    result = toolset.execute_action(
        action=Action.GOOGLECALENDAR_DELETE_EVENT,
        params={"eventId": event_id, "calendarId": calendar_id},
    )
    return str(result)

def quick_add_event(text: str, calendar_id: str = "primary"):
    """Quickly add an event using natural language.
    
    Args:
        text: Natural language description like 'Meeting with Bob tomorrow at 3pm'
        calendar_id: Calendar ID, default 'primary'
    """
    result = toolset.execute_action(
        action=Action.GOOGLECALENDAR_QUICK_ADD_EVENT,
        params={"text": text, "calendarId": calendar_id},
    )
    return str(result)

def list_calendars():
    """List all Google Calendars the user has access to."""
    result = toolset.execute_action(
        action=Action.GOOGLECALENDAR_LIST_GOOGLE_CALENDARS,
        params={},
    )
    return str(result)

def get_current_datetime(timezone_offset: str = "+00:00"):
    """Get the current date and time.
    
    Args:
        timezone_offset: Timezone offset like '+05:30', '-08:00'
    """
    result = toolset.execute_action(
        action=Action.GOOGLECALENDAR_GET_CURRENT_DATE_AND_TIME,
        params={"timezoneOffset": timezone_offset},
    )
    return str(result)


# --- Handoff functions ---

def transfer_to_scheduler():
    """Transfer to the Scheduler Agent for creating, modifying, or deleting events."""
    return scheduler_agent

def transfer_to_lookup():
    """Transfer to the Lookup Agent for finding events, checking availability, and listing calendars."""
    return lookup_agent

def transfer_to_triage():
    """Transfer back to the Triage Agent for routing."""
    return triage_agent


# --- Agent definitions ---

triage_agent = Agent(
    name="Triage Agent",
    model="gpt-4o",
    instructions="""You are a calendar triage agent. Your job is to understand the user's 
    calendar-related request and route it to the right specialist:
    
    - For CREATING, MODIFYING, DELETING, or QUICK-ADDING events → transfer to Scheduler Agent
    - For FINDING events, LISTING events, checking AVAILABILITY/FREE SLOTS, or listing calendars → transfer to Lookup Agent
    
    Ask clarifying questions if the request is ambiguous before routing.""",
    functions=[transfer_to_scheduler, transfer_to_lookup],
)

scheduler_agent = Agent(
    name="Scheduler Agent",
    model="gpt-4o",
    instructions="""You are a calendar scheduling specialist. You can:
    - Create events (use create_event with RFC3339 times)
    - Quick-add events from natural language (use quick_add_event)
    - Delete events (use delete_event, need event_id)
    - Get current date/time to help with scheduling
    
    Always confirm details with the user before creating events.
    Use get_current_datetime to know the current time when needed.
    Times should be in RFC3339 UTC format (e.g., 2024-03-15T09:00:00Z).
    
    If the user needs to look up or find events first, transfer to the Lookup Agent.""",
    functions=[
        create_event,
        quick_add_event,
        delete_event,
        get_current_datetime,
        transfer_to_lookup,
        transfer_to_triage,
    ],
)

lookup_agent = Agent(
    name="Lookup Agent",
    model="gpt-4o",
    instructions="""You are a calendar lookup specialist. You can:
    - Find events by search query and time range
    - List events on a calendar
    - Check free/busy slots for availability
    - List all calendars the user has
    - Get current date/time
    
    Present results clearly and concisely.
    If the user wants to create or modify events based on results, transfer to the Scheduler Agent.""",
    functions=[
        find_events,
        list_events,
        find_free_slots,
        list_calendars,
        get_current_datetime,
        transfer_to_scheduler,
        transfer_to_triage,
    ],
)


# --- Run ---

def main():
    client = Swarm()
    
    print("Calendar Multi-Agent Swarm")
    print("=" * 40)
    print("Type 'quit' to exit.\n")
    
    messages = []
    agent = triage_agent
    context_variables = {}
    
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit"):
            break
        
        messages.append({"role": "user", "content": user_input})
        
        response = client.run(
            agent=agent,
            messages=messages,
            context_variables=context_variables,
            debug=False,
        )
        
        # Update state for next turn
        messages = response.messages
        agent = response.agent
        context_variables = response.context_variables
        
        # Print the last assistant message
        for msg in reversed(response.messages):
            if msg.get("role") == "assistant" and msg.get("content"):
                print(f"\n{response.agent.name}: {msg['content']}\n")
                break


if __name__ == "__main__":
    main()
```

---

## 7. Authentication Setup (Required Before Running)

Before using Google Calendar with Composio, you must authenticate:

```bash
# Install Composio CLI
pip install composio-core

# Login to Composio
composio login

# Connect your Google Calendar account
composio add googlecalendar
```

This opens a browser for OAuth2 consent. Once authorized, Composio handles token management and refresh automatically.

For multi-user apps, use entity-based auth:
```python
from composio import Composio

client = Composio(api_key="your-api-key")
entity = client.get_entity(id="user-123")
# Initiate connection for this entity
connection_request = entity.initiate_connection(app_name="googlecalendar")
print(connection_request.redirectUrl)  # User visits this URL to authorize
```

---

## 8. Key Architecture Notes

### Swarm Execution Flow
1. `client.run()` sends messages to the current agent's model
2. Model may call functions (tools) → Swarm executes them
3. If a function returns an `Agent`, Swarm switches to that agent
4. Loop continues until no more function calls are needed
5. Returns final `Response` with messages, last agent, and context variables

### Composio Features
- **Managed OAuth**: Composio handles token refresh and rotation automatically
- **Entity management**: Support for multi-user setups with per-user credentials
- **Action execution**: `toolset.execute_action()` handles API calls to Google Calendar
- **Tool schemas**: `toolset.get_tools()` returns OpenAI-formatted function schemas
- **850+ integrations**: Not just Google Calendar — Gmail, Slack, GitHub, Jira, etc.

### Limitations of Swarm
- **Experimental/educational** — not production-ready (OpenAI recommends Agents SDK)
- **Stateless** — no state saved between `client.run()` calls
- **No built-in memory** — you manage conversation history yourself
- **No built-in auth** — Composio fills this gap for tool authentication

---

## 9. Alternative: Using Composio with OpenAI Agents SDK (Production)

For production, consider the OpenAI Agents SDK:

```bash
pip install openai-agents composio-openai
```

```python
from agents import Agent, Runner
from composio_openai import ComposioToolSet, Action

toolset = ComposioToolSet()
tools = toolset.get_tools(actions=[
    Action.GOOGLECALENDAR_CREATE_EVENT,
    Action.GOOGLECALENDAR_FIND_EVENT,
])

agent = Agent(
    name="Calendar Agent",
    instructions="You are a calendar assistant.",
    tools=tools,
)

result = Runner.run_sync(agent, "Create a meeting tomorrow at 10am")
print(result.final_output)
```
