"""
Multi-Agent Swarm — Calendar · Mail · Calendly · Creative
===========================================================
Thin entry point. All logic lives in the agent modules.

    python main.py
"""

import os
from dotenv import load_dotenv
from openai import OpenAI
from swarm import Swarm

from agents.registry import build_agents
from environment import initial_context

load_dotenv()

# ── Model config ────────────────────────────────────────────────────────
# Change this to any model available on your provider.
MODEL = os.getenv("MODEL", "meta-llama/llama-4-scout-17b-16e-instruct:free")


def run() -> None:
    # ── Wire up agents ──────────────────────────────────────────────────
    agents = build_agents(model=MODEL)
    director = agents["director"]

    # ── Shared environment ──────────────────────────────────────────────
    context = initial_context()

    # ── OpenRouter-compatible client ────────────────────────────────────
    openrouter_client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    )
    client = Swarm(client=openrouter_client)

    print("=" * 60)
    print("  Multi-Agent Swarm")
    print("  Calendar · Mail · Calendly · Creative")
    print("  Powered by Composio + OpenAI Swarm")
    print("-" * 60)
    print("  Type 'quit' or 'exit' to stop.")
    print("=" * 60)

    messages: list[dict] = []
    active_agent = director

    while True:
        user_input = input("\nYou: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        messages.append({"role": "user", "content": user_input})

        response = client.run(
            agent=active_agent,
            messages=messages,
            context_variables=context,
        )

        # Carry conversation and agent state forward
        messages = response.messages
        active_agent = response.agent
        context = response.context_variables

        # Print the assistant's reply
        reply = response.messages[-1].get("content", "")
        if reply:
            print(f"\n[{active_agent.name}]: {reply}")


if __name__ == "__main__":
    run()
