"""
Exercise 03: Batch Calls
Module: 05 - Smart Accounts

Objective:
    Batch multiple calls into a single user operation.
    This is a key advantage of smart accounts over EOAs.

Run:
    python exercises/python/05-smart-accounts/ex03_batch_calls.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient
from cdp.evm_call_types import EncodedCall

load_dotenv()


async def batch_user_operations() -> dict | None:
    """Send multiple calls in a single user operation.

    Returns:
        Dict with 'smart_account', 'user_op_hash', 'num_calls'.
    """
    try:
        async with CdpClient() as cdp:
            owner = await cdp.evm.create_account()
            smart_account = await cdp.evm.create_smart_account(owner=owner)

            # Fund the smart account
            await cdp.evm.request_faucet(
                address=smart_account.address,
                network="base-sepolia",
                token="eth",
            )

            # Create multiple calls to different addresses
            calls = [
                EncodedCall(
                    to="0x0000000000000000000000000000000000000001",
                    value=0,
                    data="0x",
                ),
                EncodedCall(
                    to="0x0000000000000000000000000000000000000002",
                    value=0,
                    data="0x",
                ),
            ]

            user_op = await cdp.evm.send_user_operation(
                smart_account=smart_account,
                network="base-sepolia",
                calls=calls,
            )

            return {
                "smart_account": smart_account.address,
                "user_op_hash": user_op.user_op_hash,
                "num_calls": len(calls),
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(batch_user_operations())
    if result:
        print(f"Smart Account: {result['smart_account']}")
        print(f"UserOp Hash:   {result['user_op_hash']}")
        print(f"Batched Calls: {result['num_calls']}")
        print("All calls executed atomically in a single transaction!")
    else:
        print("Exercise incomplete - implement batch_user_operations()")
