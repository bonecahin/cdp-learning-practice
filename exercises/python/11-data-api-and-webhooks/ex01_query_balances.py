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

load_dotenv()


async def query_balances_data_api() -> dict | None:
    """Query token balances using the CDP SDK's built-in methods.

    Returns:
        Dict with 'address', 'network', 'balances' (list).
    """
    # TODO: Import CdpClient from cdp
    # TODO: Create an account and fund it
    # TODO: Query balances using the account method:
    #   balances = await account.list_token_balances(network="base-sepolia")
    # TODO: Parse each balance into a readable format:
    #   parsed = [{
    #       "symbol": b.token.symbol,
    #       "amount": b.amount,
    #       "decimals": b.token.decimals,
    #   } for b in balances]
    # TODO: Return {"address": account.address, "network": "base-sepolia", "balances": parsed}
    pass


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
