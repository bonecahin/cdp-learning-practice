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

load_dotenv()


def setup_agentkit() -> dict | None:
    """Initialize AgentKit and list available tools.

    Returns:
        Dict with 'wallet_address', 'network', 'tools' (list of tool names).
    """
    # TODO: Import from coinbase_agentkit:
    #   from coinbase_agentkit import AgentKit, AgentKitConfig, CdpWalletProvider, CdpWalletProviderConfig
    # TODO: Create a wallet provider:
    #   wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
    #       network_id="base-sepolia",
    #   ))
    # TODO: Create AgentKit instance:
    #   agent_kit = AgentKit(AgentKitConfig(wallet_provider=wallet_provider))
    # TODO: Get available tools:
    #   tools = agent_kit.get_tools()
    # TODO: Return {
    #   "wallet_address": wallet_provider.get_address(),
    #   "network": wallet_provider.get_network(),
    #   "tools": [tool.name for tool in tools],
    # }
    pass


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
