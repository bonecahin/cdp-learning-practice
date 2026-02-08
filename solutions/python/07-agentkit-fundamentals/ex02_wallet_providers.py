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


import os
from dotenv import load_dotenv
from coinbase_agentkit import (
    CdpWalletProvider,
    CdpWalletProviderConfig,
    CdpEvmWalletProvider,
    CdpEvmWalletProviderConfig,
)

load_dotenv()


def compare_wallet_providers() -> dict | None:
    """Create and compare different wallet provider types.

    Returns:
        Dict with provider details for comparison.
    """
    try:
        # Basic CdpWalletProvider - general purpose, supports multiple chains
        basic = CdpWalletProvider(CdpWalletProviderConfig(
            network_id="base-sepolia",
        ))

        # CdpEvmWalletProvider - EVM-specific, uses wallet_secret for key derivation
        evm = CdpEvmWalletProvider(CdpEvmWalletProviderConfig(
            network_id="base-sepolia",
            wallet_secret=os.getenv("CDP_WALLET_SECRET"),
        ))

        return {
            "basic": {
                "address": basic.get_address(),
                "network": basic.get_network(),
            },
            "evm": {
                "address": evm.get_address(),
                "network": evm.get_network(),
            },
        }
    except Exception as e:
        print(f"Error: {e}")
        return None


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
