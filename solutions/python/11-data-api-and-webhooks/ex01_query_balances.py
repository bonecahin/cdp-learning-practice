"""
Exercise 01: Query Balances via Data API
Module: 11 - Data API & Webhooks

Objective:
    Use the CDP Data API to query wallet balances and token information.

Run:
    python exercises/python/11-data-api-and-webhooks/ex01_query_balances.py

Docs:
    https://docs.cdp.coinbase.com/data/get-started/overview
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


async def query_balances_data_api() -> dict | None:
    """Query token balances using the CDP SDK's built-in methods.

    Returns:
        Dict with 'address', 'network', 'balances' (list).
    """
    try:
        async with CdpClient() as cdp:
            account = await cdp.evm.create_account()

            await cdp.evm.request_faucet(
                address=account.address,
                network="base-sepolia",
                token="eth",
            )
            await cdp.evm.request_faucet(
                address=account.address,
                network="base-sepolia",
                token="usdc",
            )

            balances = await account.list_token_balances(network="base-sepolia")

            parsed = [
                {
                    "symbol": b.token.symbol,
                    "amount": str(b.amount),
                    "decimals": b.token.decimals,
                }
                for b in balances
            ]

            return {
                "address": account.address,
                "network": "base-sepolia",
                "balances": parsed,
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(query_balances_data_api())
    if result:
        print(f"Address: {result['address']}")
        print(f"Network: {result['network']}")
        print(f"\nBalances:")
        for b in result["balances"]:
            print(f"  {b['symbol']}: {b['amount']} ({b['decimals']} decimals)")
    else:
        print("Exercise incomplete - implement query_balances_data_api()")
