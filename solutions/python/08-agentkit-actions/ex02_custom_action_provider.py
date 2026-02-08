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
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpWalletProvider,
    CdpWalletProviderConfig,
    action_provider,
    action,
)

load_dotenv()


@action_provider("PriceChecker")
class PriceCheckerProvider:
    """Custom action provider that checks token prices."""

    @action(name="check_price", description="Check the current price of a token")
    def check_price(self, token_symbol: str) -> str:
        """Check the price of a given token symbol."""
        return f"Price check requested for {token_symbol}"


def create_custom_provider() -> dict | None:
    """Create a custom action provider and register it with AgentKit.

    Returns:
        Dict with 'custom_tools' (list of custom tool names) and 'total_tools' count.
    """
    try:
        wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
            network_id="base-sepolia",
        ))

        agent_kit = AgentKit(AgentKitConfig(
            wallet_provider=wallet_provider,
            action_providers=[PriceCheckerProvider()],
        ))

        tools = agent_kit.get_tools()
        tool_names = [t.name for t in tools]

        return {
            "custom_tools": [n for n in tool_names if n == "check_price"],
            "total_tools": len(tools),
        }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = create_custom_provider()
    if result:
        print(f"Custom Tools: {result['custom_tools']}")
        print(f"Total Tools:  {result['total_tools']}")
    else:
        print("Exercise incomplete - implement create_custom_provider()")
