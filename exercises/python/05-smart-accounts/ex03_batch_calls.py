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

load_dotenv()


async def batch_user_operations() -> dict | None:
    """Send multiple calls in a single user operation.

    Returns:
        Dict with 'smart_account', 'user_op_hash', 'num_calls'.
    """
    # TODO: Import CdpClient from cdp
    # TODO: from cdp.evm_call_types import EncodedCall
    # TODO: Create owner + smart account, fund it
    # TODO: Create multiple calls (e.g., two zero-value calls to different addresses):
    #   calls = [
    #       EncodedCall(to="0x0000...0001", value=0, data="0x"),
    #       EncodedCall(to="0x0000...0002", value=0, data="0x"),
    #   ]
    # TODO: Send as single user operation:
    #   user_op = await cdp.evm.send_user_operation(
    #       smart_account=smart_account, network="base-sepolia", calls=calls
    #   )
    # TODO: Return result dict with num_calls=len(calls)
    pass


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
