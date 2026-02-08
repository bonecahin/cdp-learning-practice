"""
Exercise 02: Wallet Providers
Module: 07 - AgentKit Fundamentals

Objective:
    Explore different wallet providers: CdpWalletProvider, CdpEvmWalletProvider,
    and understand when to use each.

Run:
    python exercises/python/07-agentkit-fundamentals/ex02_wallet_providers.py
"""
from __future__ import annotations


from dotenv import load_dotenv

load_dotenv()


def compare_wallet_providers() -> dict | None:
    """Create and compare different wallet provider types.

    Returns:
        Dict with provider details for comparison.
    """
    # TODO: Import wallet providers from coinbase_agentkit:
    #   from coinbase_agentkit import (
    #       CdpWalletProvider, CdpWalletProviderConfig,
    #       CdpEvmWalletProvider, CdpEvmWalletProviderConfig,
    #   )
    # TODO: Create a basic CdpWalletProvider:
    #   basic = CdpWalletProvider(CdpWalletProviderConfig(network_id="base-sepolia"))
    # TODO: Create a CdpEvmWalletProvider (uses wallet_secret for key derivation):
    #   evm = CdpEvmWalletProvider(CdpEvmWalletProviderConfig(
    #       network_id="base-sepolia",
    #       wallet_secret=os.getenv("CDP_WALLET_SECRET"),
    #   ))
    # TODO: Return comparison:
    #   {
    #       "basic": {"address": basic.get_address(), "network": basic.get_network()},
    #       "evm": {"address": evm.get_address(), "network": evm.get_network()},
    #   }
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = compare_wallet_providers()
    if result:
        print("Wallet Provider Comparison:")
        print(f"\nCdpWalletProvider:")
        print(f"  Address: {result['basic']['address']}")
        print(f"  Network: {result['basic']['network']}")
        print(f"\nCdpEvmWalletProvider:")
        print(f"  Address: {result['evm']['address']}")
        print(f"  Network: {result['evm']['network']}")
    else:
        print("Exercise incomplete - implement compare_wallet_providers()")
