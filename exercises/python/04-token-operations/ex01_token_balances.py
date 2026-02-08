"""
Exercise 01: Token Balances
Module: 04 - Token Operations

Objective:
    Query token balances for an account on Base Sepolia.
    Learn to parse raw amounts into human-readable values.

Run:
    python exercises/python/04-token-operations/ex01_token_balances.py
"""
from __future__ import annotations


import asyncio
from decimal import Decimal
from dotenv import load_dotenv

load_dotenv()


def to_human_readable(raw_amount: str, decimals: int) -> Decimal:
    """Convert a raw token amount to human-readable decimal form."""
    # TODO: Divide raw_amount by 10 ** decimals using Decimal for precision
    # Hint: return Decimal(raw_amount) / Decimal(10 ** decimals)
    pass


async def check_balances() -> list[dict] | None:
    """Create an account, fund it, and query its token balances.

    Returns:
        List of dicts with 'symbol', 'raw_amount', 'decimals', 'human_amount'.
    """
    # TODO: Import CdpClient from cdp
    # TODO: Create an EVM account
    # TODO: Request faucet funds (ETH and USDC):
    #   await cdp.evm.request_faucet(address=account.address, network="base-sepolia", token="eth")
    #   await cdp.evm.request_faucet(address=account.address, network="base-sepolia", token="usdc")
    # TODO: Query balances:
    #   balances = await account.list_token_balances(network="base-sepolia")
    # TODO: Return list of parsed balance dicts
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    results = asyncio.run(check_balances())
    if results:
        print("Token Balances:")
        print("-" * 50)
        for b in results:
            print(f"  {b['symbol']:>6}: {b['human_amount']} (raw: {b['raw_amount']})")
    else:
        print("Exercise incomplete - implement check_balances()")
