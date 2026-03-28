"""
Multi-Agent Swarm — Calendar · Mail · Calendly · Creative
===========================================================
LangGraph-based multi-agent system with Composio tools.

    python main.py
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from tools import get_all_tools

load_dotenv()

# ── Model config ────────────────────────────────────────────────────────
# OpenRouter-compatible model
MODEL = os.getenv("MODEL", "meta-llama/llama-4-scout-17b-16e-instruct:free")


def run() -> None:
    # ── Initialize Composio with LangGraph provider ────────────────────
    composio = Composio(provider=LanggraphProvider())

    # ── OpenRouter-compatible LLM ───────────────────────────────────────
    llm = ChatOpenAI(
        model=MODEL,
        openai_api_base="https://openrouter.ai/api/v1",
        openai_api_key=os.environ["OPENROUTER_API_KEY"],
    )

    # ── Create session and get tools ────────────────────────────────────
    tools = get_all_tools()

    # ── Create LangGraph agent ──────────────────────────────────────────
    agent = create_react_agent(llm, tools)

    print("=" * 60)
    print("  Multi-Agent Swarm")
    print("  Calendar · Mail · Calendly · Creative")
    print("  Powered by Composio + LangGraph")
    print("-" * 60)
    print("  Type 'quit' or 'exit' to stop.")
    print("=" * 60)

    while True:
        user_input = input("\nYou: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        try:
            # Run the agent with the user input
            result = agent.invoke({
                "messages": [("user", user_input)]
            })

            # Print the final response
            final_message = result["messages"][-1]
            print(f"\nAgent: {final_message.content}")

        except Exception as e:
            print(f"\nError: {e}")
            print("Try again or check your API keys and connections.")


if __name__ == "__main__":
    run()
