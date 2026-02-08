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

load_dotenv()

WETH = "0x4200000000000000000000000000000000000006"
USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"


async def gasless_swap() -> dict | None:
    """Execute a gasless swap via a smart account with paymaster.

    Returns:
        Dict with 'smart_account_address', 'user_op_hash', 'owner_address'.
    """
    # TODO: Import CdpClient from cdp
    # TODO: from cdp.actions.evm.swap import SmartAccountSwapOptions
    # TODO: Create an owner account and a smart account:
    #   owner = await cdp.evm.create_account()
    #   smart_account = await cdp.evm.create_smart_account(owner=owner)
    # TODO: Fund the smart account
    # TODO: Execute a gasless swap:
    #   result = await smart_account.swap(SmartAccountSwapOptions(
    #       network="base-sepolia",
    #       from_token=WETH, to_token=USDC,
    #       from_amount="100000000000000",
    #       slippage_bps=100,
    #       paymaster_url="<your_paymaster_url>",  # requires a paymaster service
    #   ))
    # TODO: Wait for the user operation:
    #   receipt = await smart_account.wait_for_user_operation(user_op_hash=result.user_op_hash)
    # TODO: Return result dict
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(gasless_swap())
    if result:
        print(f"Owner:         {result['owner_address']}")
        print(f"Smart Account: {result['smart_account_address']}")
        print(f"User Op Hash:  {result['user_op_hash']}")
    else:
        print("Exercise incomplete - implement gasless_swap()")
