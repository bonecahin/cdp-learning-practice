"""
Exercise 01: Built-in Action Providers
Module: 08 - AgentKit Actions

Objective:
    Explore and use AgentKit's built-in action providers beyond the default
    WalletActionProvider.

Run:
    python exercises/python/08-agentkit-actions/ex01_builtin_actions.py
"""
from __future__ import annotations


from dotenv import load_dotenv
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpWalletProvider,
    CdpWalletProviderConfig,
    WalletActionProvider,
)

load_dotenv()


def explore_action_providers() -> dict | None:
    """Configure AgentKit with multiple action providers and list all tools.

    Returns:
        Dict with 'providers' (list) and 'all_tools' (list of tool names).
    """
    try:
        wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
            network_id="base-sepolia",
        ))

        agent_kit = AgentKit(AgentKitConfig(
            wallet_provider=wallet_provider,
            action_providers=[WalletActionProvider()],
        ))

        tools = agent_kit.get_tools()

        return {
            "providers": ["WalletActionProvider"],
            "all_tools": [t.name for t in tools],
        }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = explore_action_providers()
    if result:
        print(f"Action Providers: {result['providers']}")
        print(f"\nAll Available Tools ({len(result['all_tools'])}):")
        for name in result["all_tools"]:
            print(f"  - {name}")
    else:
        print("Exercise incomplete - implement explore_action_providers()")
