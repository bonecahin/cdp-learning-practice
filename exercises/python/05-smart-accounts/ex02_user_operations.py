"""
Exercise 02: User Operations
Module: 05 - Smart Accounts

Objective:
    Send a user operation through a smart account using ERC-4337.

Run:
    python exercises/python/05-smart-accounts/ex02_user_operations.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv

load_dotenv()


async def send_user_operation() -> dict | None:
    """Send a user operation via a smart account.

    Returns:
        Dict with 'smart_account', 'user_op_hash', 'status'.
    """
    # TODO: Import CdpClient from cdp
    # TODO: from cdp.evm_call_types import EncodedCall
    # TODO: Create owner + smart account
    # TODO: Fund the smart account via faucet
    # TODO: Send a user operation:
    #   user_op = await cdp.evm.send_user_operation(
    #       smart_account=smart_account,
    #       network="base-sepolia",
    #       calls=[EncodedCall(
    #           to="0x0000000000000000000000000000000000000000",
    #           value=0,
    #           data="0x",
    #       )]
    #   )
    # TODO: Wait for completion:
    #   receipt = await smart_account.wait_for_user_operation(user_op_hash=user_op.user_op_hash)
    # TODO: Return result dict
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(send_user_operation())
    if result:
        print(f"Smart Account: {result['smart_account']}")
        print(f"UserOp Hash:   {result['user_op_hash']}")
        print(f"Status:        {result['status']}")
    else:
        print("Exercise incomplete - implement send_user_operation()")
