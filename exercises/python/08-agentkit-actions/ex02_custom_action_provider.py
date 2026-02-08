"""
Exercise 02: Custom Action Provider
Module: 08 - AgentKit Actions

Objective:
    Create a custom action provider that extends AgentKit with your own tools.

Run:
    python exercises/python/08-agentkit-actions/ex02_custom_action_provider.py
"""
from __future__ import annotations


from dotenv import load_dotenv

load_dotenv()


def create_custom_provider() -> dict | None:
    """Create a custom action provider and register it with AgentKit.

    Returns:
        Dict with 'custom_tools' (list of custom tool names) and 'total_tools' count.
    """
    # TODO: Import from coinbase_agentkit:
    #   from coinbase_agentkit import (
    #       AgentKit, AgentKitConfig,
    #       CdpWalletProvider, CdpWalletProviderConfig,
    #       action_provider, action,
    #   )
    # TODO: Define a custom action provider class using decorators:
    #   @action_provider("PriceChecker")
    #   class PriceCheckerProvider:
    #       @action(name="check_price", description="Check the current price of a token")
    #       def check_price(self, token_symbol: str) -> str:
    #           return f"Price check requested for {token_symbol}"
    # TODO: Create AgentKit with your custom provider:
    #   agent_kit = AgentKit(AgentKitConfig(
    #       wallet_provider=wallet_provider,
    #       action_providers=[PriceCheckerProvider()],
    #   ))
    # TODO: Return tool information
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = create_custom_provider()
    if result:
        print(f"Custom Tools: {result['custom_tools']}")
        print(f"Total Tools:  {result['total_tools']}")
    else:
        print("Exercise incomplete - implement create_custom_provider()")
