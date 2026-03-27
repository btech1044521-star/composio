# Multi-Agent Swarm — Calendar · Mail · Calendly · Creative

A loosely coupled multi-agent system using **OpenAI Swarm** and **Composio**.  
Each agent is an independent module. The Director controls all handoffs through a shared environment.

## Architecture

```
composio/
├── main.py                  # Thin entry point
├── environment.py           # Shared context all agents operate on
├── agents/
│   ├── __init__.py
│   ├── registry.py          # Wires agents together (only coupling point)
│   ├── director_agent.py    # Top-level orchestrator
│   ├── calendar_agent.py    # Google Calendar specialist
│   ├── mailer_agent.py      # Gmail specialist
│   ├── calendly_agent.py    # Scheduling link specialist
│   ├── planner_agent.py     # Creative strategist (plans + reviews)
│   └── writer_agent.py      # Creative writer (drafts copy)
├── tools/
│   ├── __init__.py
│   └── composio_tools.py    # Composio action definitions
├── requirements.txt
├── .env.example
└── README.md
```

### How it works

```
         User
          │
          ▼
     ┌──────────┐
     │ Director  │  ← understands intent, sets task_brief,
     │           │    delegates to the right specialist
     └──┬─┬─┬─┬─┘
        │ │ │ │
   ┌────┘ │ │ └────┐
   ▼      ▼ ▼      ▼
Calendar Mailer Calendly  Planner
 Agent   Agent   Agent     Agent
                    │         │
                    │    ┌────┘
                    │    ▼
                    │  Writer ──→ Planner (review loop)
                    │    Agent
                    │         │
                    └─────────┘
                (Calendly link → Mailer)
                (Writer draft → Mailer)
```

### Design principles

- **Loose coupling**: No agent imports another. Handoffs go through a registry-injected dict of callables.
- **Single environment**: All agents read/write a shared `context_variables` dict — task brief, draft content, Calendly links, email fields, action log.
- **Director controls flow**: Every specialist returns to the Director when done. The Director decides the next step.
- **Planner ↔ Writer swarm**: The two creative agents loop (plan → write → review → revise) until content is approved, then hand off to Director or Mailer.

### Agents

| Agent | Role | Tools |
|---|---|---|
| **Director** | Routes requests, manages compound workflows | — |
| **Calendar** | Create/find/update/delete Google Calendar events | `GOOGLECALENDAR_*` |
| **Mailer** | Send/draft/reply/read Gmail emails | `GMAIL_*` |
| **Calendly** | Create scheduling links, list events/availability | `CALENDLY_*` |
| **Planner** | Plans outlines, reviews Writer's drafts | — (pure LLM) |
| **Writer** | Writes polished copy, submits to Planner for review | — (pure LLM) |

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   pip install git+https://github.com/openai/swarm.git
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Add your OPENAI_API_KEY and COMPOSIO_API_KEY
   ```

3. **Connect integrations via Composio:**
   ```bash
   composio add googlecalendar
   composio add gmail
   composio add calendly
   ```

4. **Run:**
   ```bash
   python main.py
   ```

## Example Prompts

```
"Schedule a team standup every Monday at 9am"
"What's on my calendar this week?"
"Draft an outreach email to john@example.com about our new product"
"Create a Calendly scheduling link and email it to the team"
"Plan and write a blog post about AI productivity tools"
"Send a follow-up email about yesterday's meeting"
```

## Environment Variables

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key |
| `COMPOSIO_API_KEY` | Your Composio API key |
