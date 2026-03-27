"""
Agent registry — the single wiring point.

Each agent module exposes a `create(handoff)` factory.
The registry:
  1. Creates lazy handoff callables (so forward‑references work).
  2. Calls every factory with the handoff dict.
  3. Exposes the finished agents for the runner to use.

No agent module imports another agent module — all coupling lives here.
"""

from . import (
    director_agent,
    calendar_agent,
    mailer_agent,
    calendly_agent,
    planner_agent,
    writer_agent,
)

# ── Storage ────────────────────────────────────────────────────────────────

_agents: dict = {}


def _lazy(name: str):
    """Return a callable that resolves an agent by name at call‑time."""
    def _resolve():
        return _agents[name]
    return _resolve


def build_agents(model: str = "gpt-4o") -> dict:
    """Wire up all agents and return {name: Agent} mapping."""

    # Handoff dict — every value is a lazy callable
    handoff = {
        "director": _lazy("director"),
        "calendar": _lazy("calendar"),
        "mailer":   _lazy("mailer"),
        "calendly": _lazy("calendly"),
        "planner":  _lazy("planner"),
        "writer":   _lazy("writer"),
    }

    # Create agents (order doesn't matter thanks to lazy resolution)
    _agents["director"] = director_agent.create(handoff, model=model)
    _agents["calendar"] = calendar_agent.create(handoff, model=model)
    _agents["mailer"]   = mailer_agent.create(handoff, model=model)
    _agents["calendly"] = calendly_agent.create(handoff, model=model)
    _agents["planner"]  = planner_agent.create(handoff, model=model)
    _agents["writer"]   = writer_agent.create(handoff, model=model)

    return dict(_agents)
