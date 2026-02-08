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
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()

WETH = "0x4200000000000000000000000000000000000006"
USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"


async def quote_and_execute() -> dict | None:
    """Get a swap quote and conditionally execute it.

    Returns:
        Dict with 'liquidity_available', 'expected_output', 'executed', 'tx_hash'.
    """
    try:
        async with CdpClient() as cdp:
            account = await cdp.evm.get_or_create_account(name="quote-exercise")

            await cdp.evm.request_faucet(
                address=account.address,
                network="base-sepolia",
                token="eth",
            )

            quote = await account.quote_swap(
                from_token=WETH,
                to_token=USDC,
                from_amount="100000000000000",  # 0.0001 WETH
                network="base-sepolia",
                slippage_bps=100,
            )

            liquidity_available = quote.liquidity_available
            expected_output = quote.to_amount

            if liquidity_available:
                result = await quote.execute()
                return {
                    "liquidity_available": True,
                    "expected_output": expected_output,
                    "executed": True,
                    "tx_hash": result.transaction_hash,
                }
            else:
                return {
                    "liquidity_available": False,
                    "expected_output": expected_output,
                    "executed": False,
                    "tx_hash": None,
                }
    except Exception as e:
        print(f"Error: {e}")
        return None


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
