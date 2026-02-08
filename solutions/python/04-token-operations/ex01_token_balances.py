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
from cdp import CdpClient

load_dotenv()


def to_human_readable(raw_amount: str, decimals: int) -> Decimal:
    """Convert a raw token amount to human-readable decimal form."""
    return Decimal(raw_amount) / Decimal(10 ** decimals)


async def check_balances() -> list[dict] | None:
    """Create an account, fund it, and query its token balances.

    Returns:
        List of dicts with 'symbol', 'raw_amount', 'decimals', 'human_amount'.
    """
    try:
        async with CdpClient() as cdp:
            account = await cdp.evm.create_account()

            await cdp.evm.request_faucet(
                address=account.address, network="base-sepolia", token="eth"
            )
            await cdp.evm.request_faucet(
                address=account.address, network="base-sepolia", token="usdc"
            )

            balances = await account.list_token_balances(network="base-sepolia")

            parsed = []
            for b in balances:
                raw = str(b.amount)
                decimals = b.token.decimals
                parsed.append({
                    "symbol": b.token.symbol,
                    "raw_amount": raw,
                    "decimals": decimals,
                    "human_amount": str(to_human_readable(raw, decimals)),
                })
            return parsed
    except Exception as e:
        print(f"Error: {e}")
        return None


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
