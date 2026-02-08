"""
Exercise 02: Token Swap (All-in-One)
Module: 04 - Token Operations

Objective:
    Execute an all-in-one token swap using the CDP SDK.
    Swap WETH to USDC on Base Sepolia.

Run:
    python exercises/python/04-token-operations/ex02_token_swap.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient
from cdp.actions.evm.swap import AccountSwapOptions

load_dotenv()

# Token addresses on Base Sepolia
WETH = "0x4200000000000000000000000000000000000006"
USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"


async def execute_swap() -> dict | None:
    """Execute an all-in-one swap from WETH to USDC.

    Returns:
        Dict with 'tx_hash', 'from_token', 'to_token', 'from_amount'.
    """
    try:
        async with CdpClient() as cdp:
            account = await cdp.evm.get_or_create_account(name="swap-exercise")

            await cdp.evm.request_faucet(
                address=account.address,
                network="base-sepolia",
                token="eth",
            )

            result = await account.swap(AccountSwapOptions(
                network="base-sepolia",
                from_token=WETH,
                to_token=USDC,
                from_amount="100000000000000",  # 0.0001 WETH
                slippage_bps=100,  # 1% slippage
            ))

            return {
                "tx_hash": result.transaction_hash,
                "from_token": "WETH",
                "to_token": "USDC",
                "from_amount": "0.0001",
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(execute_swap())
    if result:
        print(f"Swap: {result['from_amount']} {result['from_token']} -> {result['to_token']}")
        print(f"TX:   {result['tx_hash']}")
    else:
        print("Exercise incomplete - implement execute_swap()")
