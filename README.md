# Multi-Agent Swarm — Calendar · Mail · Calendly · Creative

A LangGraph-based multi-agent system using **Composio** tools with **OpenRouter** models.

## Architecture

```
User Input
    │
    ▼
┌──────────────┐
│  LangGraph   │
│   Agent      │
│              │
│  • Calendar  │ ← Google Calendar tools
│  • Mail      │ ← Gmail tools
│  • Calendly  │ ← Scheduling tools
│  • Notion    │ ← Notion tools
└──────────────┘
       │
       ▼
   Composio APIs
```

### Single Agent with Multiple Tools

Unlike the previous Swarm approach with multiple specialized agents, this uses **one LangGraph agent** with access to all tools from your connected integrations:

- **Google Calendar**: Create, find, update, delete events
- **Gmail**: Send, draft, reply, search emails
- **Calendly**: Create scheduling links, manage events
- **Notion**: Database and page operations

## Setup

1. **Install dependencies:**
   ```bash
   pip install composio composio_langgraph langgraph langchain_openai
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Add your OPENROUTER_API_KEY and COMPOSIO_API_KEY
   ```

3. **Connect integrations via Composio:**
   ```bash
   composio login
   composio add googlecalendar
   composio add gmail
   composio add calendly
   composio add notion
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
"Create a new Notion page for project planning"
"Send a follow-up email about yesterday's meeting"
```

## Environment Variables

| Variable | Description |
|---|---|
| `OPENROUTER_API_KEY` | Your OpenRouter API key |
| `COMPOSIO_API_KEY` | Your Composio API key (fallback for all tools) |
| `COMPOSIO_GOOGLECALENDAR_KEY` | Composio key for Google Calendar integration (optional)
| `COMPOSIO_GMAIL_KEY` | Composio key for Gmail integration (optional)
| `COMPOSIO_CALENDLY_KEY` | Composio key for Calendly integration (optional)
| `COMPOSIO_NOTION_KEY` | Composio key for Notion integration (optional)
| `MODEL` | OpenRouter model (default: `meta-llama/llama-4-scout-17b-16e-instruct:free`) |

### Free Models on OpenRouter

| Model | Key |
|---|---|
| Llama 4 Scout 17B (default) | `meta-llama/llama-4-scout-17b-16e-instruct:free` |
| Gemma 3 27B | `google/gemma-3-27b-it:free` |
| Llama 3.1 8B | `meta-llama/llama-3.1-8b-instruct:free` |
| Mistral 7B | `mistralai/mistral-7b-instruct:free` |
