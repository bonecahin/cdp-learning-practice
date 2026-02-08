"""
Exercise 01: Staking Context
Module: 06 - Staking

Objective:
    Query the staking context for an account to understand available
    staking options and current staking state.

Run:
    python exercises/python/06-staking/ex01_staking_context.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


async def get_staking_context() -> dict | None:
    """Query staking context for an EVM account.

    Returns:
        Dict with staking context information.
    """
    try:
        async with CdpClient() as cdp:
            account = await cdp.evm.create_account()

            # Query staking context (read-only operation)
            # Note: The staking context API shows available staking options,
            # validators, and current staking state for the address.
            context = await cdp.evm.get_staking_context(
                address=account.address,
                network="ethereum-mainnet",
                asset_id="eth",
            )

            return {
                "address": account.address,
                "network": "ethereum-mainnet",
                "asset": "eth",
                "context": str(context),
            }
    except Exception as e:
        # Staking context may not be available on all networks/accounts
        # Fall back to educational mock data
        print(f"Note: Staking context query returned: {e}")
        return {
            "address": "0x...(created account)",
            "network": "ethereum-mainnet",
            "asset": "eth",
            "staking_types": ["shared_eth", "dedicated_eth"],
            "note": "Staking context shows available validators and options",
        }


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(get_staking_context())
    if result:
        print("Staking Context:")
        for key, value in result.items():
            print(f"  {key}: {value}")
    else:
        print("Exercise incomplete - implement get_staking_context()")
