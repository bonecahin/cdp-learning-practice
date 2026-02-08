"""
Exercise 01: AgentKit Setup
Module: 07 - AgentKit Fundamentals

Objective:
    Initialize AgentKit with a wallet provider and explore the available tools.

Run:
    python exercises/python/07-agentkit-fundamentals/ex01_agentkit_setup.py
"""
from __future__ import annotations


from dotenv import load_dotenv
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpWalletProvider,
    CdpWalletProviderConfig,
)

load_dotenv()


def setup_agentkit() -> dict | None:
    """Initialize AgentKit and list available tools.

    Returns:
        Dict with 'wallet_address', 'network', 'tools' (list of tool names).
    """
    try:
        wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
            network_id="base-sepolia",
        ))
        agent_kit = AgentKit(AgentKitConfig(wallet_provider=wallet_provider))
        tools = agent_kit.get_tools()

        return {
            "wallet_address": wallet_provider.get_address(),
            "network": wallet_provider.get_network(),
            "tools": [tool.name for tool in tools],
        }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = setup_agentkit()
    if result:
        print(f"Wallet:  {result['wallet_address']}")
        print(f"Network: {result['network']}")
        print(f"\nAvailable Tools ({len(result['tools'])}):")
        for name in result["tools"]:
            print(f"  - {name}")
    else:
        print("Exercise incomplete - implement setup_agentkit()")
