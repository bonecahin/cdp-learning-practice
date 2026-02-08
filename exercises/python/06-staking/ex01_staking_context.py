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

load_dotenv()


async def get_staking_context() -> dict | None:
    """Query staking context for an EVM account.

    Returns:
        Dict with staking context information.
    """
    # TODO: Import CdpClient from cdp
    # TODO: Create an account
    # TODO: Get staking context (this is a read-only operation):
    #   context = await cdp.evm.get_staking_context(
    #       address=account.address,
    #       network="ethereum-mainnet",
    #       asset_id="eth",
    #   )
    # TODO: Return context information
    # Note: Staking context shows available staking options, validators, etc.
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(get_staking_context())
    if result:
        print("Staking Context:")
        for key, value in result.items():
            print(f"  {key}: {value}")
    else:
        print("Exercise incomplete - implement get_staking_context()")
