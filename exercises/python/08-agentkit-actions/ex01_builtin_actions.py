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

load_dotenv()


def explore_action_providers() -> dict | None:
    """Configure AgentKit with multiple action providers and list all tools.

    Returns:
        Dict with 'providers' (list) and 'all_tools' (list of tool names).
    """
    # TODO: Import from coinbase_agentkit:
    #   from coinbase_agentkit import (
    #       AgentKit, AgentKitConfig,
    #       CdpWalletProvider, CdpWalletProviderConfig,
    #       WalletActionProvider,
    #   )
    # TODO: Create wallet provider
    # TODO: Create AgentKit with explicit action providers:
    #   agent_kit = AgentKit(AgentKitConfig(
    #       wallet_provider=wallet_provider,
    #       action_providers=[WalletActionProvider()],
    #   ))
    # TODO: Get and list all tools:
    #   tools = agent_kit.get_tools()
    # TODO: Return {"providers": ["WalletActionProvider"], "all_tools": [t.name for t in tools]}
    pass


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
