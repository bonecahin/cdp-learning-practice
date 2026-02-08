"""
Exercise 03: Basic Agent
Module: 07 - AgentKit Fundamentals

Objective:
    Build a minimal agent that uses AgentKit tools to inspect
    wallet details and check balances -- without an LLM.

Run:
    python exercises/python/07-agentkit-fundamentals/ex03_basic_agent.py
"""
from __future__ import annotations


from dotenv import load_dotenv
from coinbase_agentkit import AgentKit

load_dotenv()


def run_basic_agent() -> dict | None:
    """Create an AgentKit instance and manually invoke tools.

    Returns:
        Dict with 'wallet_details' and 'balance' from tool invocations.
    """
    try:
        agent_kit = AgentKit()
        tools = agent_kit.get_tools()

        # Find and invoke the get_wallet_details tool
        wallet_tool = next(t for t in tools if t.name == "get_wallet_details")
        wallet_details = wallet_tool.func()

        # Find and invoke the get_balance tool
        balance_tool = next(t for t in tools if t.name == "get_balance")
        balance = balance_tool.func(asset_id="eth")

        return {
            "wallet_details": wallet_details,
            "balance": balance,
        }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = run_basic_agent()
    if result:
        print("Agent Wallet Details:")
        print(f"  {result['wallet_details']}")
        print(f"\nETH Balance:")
        print(f"  {result['balance']}")
    else:
        print("Exercise incomplete - implement run_basic_agent()")
