"""
Exercise 04: Gas Sponsorship with Smart Account Swaps
Module: 04 - Token Operations

Objective:
    Execute a gasless swap using a smart account and paymaster.

Run:
    python exercises/python/04-token-operations/ex04_gas_sponsorship.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient
from cdp.actions.evm.swap import SmartAccountSwapOptions

load_dotenv()

WETH = "0x4200000000000000000000000000000000000006"
USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"


async def gasless_swap() -> dict | None:
    """Execute a gasless swap via a smart account with paymaster.

    Returns:
        Dict with 'smart_account_address', 'user_op_hash', 'owner_address'.
    """
    try:
        async with CdpClient() as cdp:
            owner = await cdp.evm.create_account()
            smart_account = await cdp.evm.create_smart_account(owner=owner)

            # Fund the smart account with ETH (wraps to WETH for swap)
            await cdp.evm.request_faucet(
                address=smart_account.address,
                network="base-sepolia",
                token="eth",
            )

            # Note: paymaster_url requires a configured paymaster service
            # For educational purposes, this demonstrates the pattern
            result = await smart_account.swap(SmartAccountSwapOptions(
                network="base-sepolia",
                from_token=WETH,
                to_token=USDC,
                from_amount="100000000000000",
                slippage_bps=100,
                paymaster_url="https://paymaster.base.org",  # requires a real paymaster
            ))

            receipt = await smart_account.wait_for_user_operation(
                user_op_hash=result.user_op_hash
            )

            return {
                "owner_address": owner.address,
                "smart_account_address": smart_account.address,
                "user_op_hash": result.user_op_hash,
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(gasless_swap())
    if result:
        print(f"Owner:         {result['owner_address']}")
        print(f"Smart Account: {result['smart_account_address']}")
        print(f"User Op Hash:  {result['user_op_hash']}")
    else:
        print("Exercise incomplete - implement gasless_swap()")
