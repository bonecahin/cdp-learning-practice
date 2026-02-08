"""
Exercise 03: Quote-Then-Execute Swap
Module: 04 - Token Operations

Objective:
    Get a swap quote, inspect it, then execute only if conditions are met.

Run:
    python exercises/python/04-token-operations/ex03_quote_then_execute.py
"""
from __future__ import annotations


import asyncio
from decimal import Decimal
from dotenv import load_dotenv

load_dotenv()

WETH = "0x4200000000000000000000000000000000000006"
USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"


async def quote_and_execute() -> dict | None:
    """Get a swap quote and conditionally execute it.

    Returns:
        Dict with 'liquidity_available', 'expected_output', 'executed', 'tx_hash'.
    """
    # TODO: Import CdpClient from cdp
    # TODO: Get or create a funded account
    # TODO: Get a quote:
    #   quote = await account.quote_swap(
    #       from_token=WETH, to_token=USDC,
    #       from_amount="100000000000000",  # 0.0001 WETH
    #       network="base-sepolia", slippage_bps=100,
    #   )
    # TODO: Inspect the quote:
    #   - Check quote.liquidity_available
    #   - Check quote.to_amount (expected output in USDC units)
    # TODO: Execute only if liquidity is available:
    #   result = await quote.execute()
    # TODO: Return result dict
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(quote_and_execute())
    if result:
        print(f"Liquidity:  {result['liquidity_available']}")
        print(f"Expected:   {result['expected_output']} USDC")
        print(f"Executed:   {result['executed']}")
        if result.get("tx_hash"):
            print(f"TX Hash:    {result['tx_hash']}")
    else:
        print("Exercise incomplete - implement quote_and_execute()")
