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
from cdp import CdpClient
from cdp.evm_call_types import EncodedCall

load_dotenv()


async def send_user_operation() -> dict | None:
    """Send a user operation via a smart account.

    Returns:
        Dict with 'smart_account', 'user_op_hash', 'status'.
    """
    try:
        async with CdpClient() as cdp:
            owner = await cdp.evm.create_account()
            smart_account = await cdp.evm.create_smart_account(owner=owner)

            # Fund the smart account via faucet
            await cdp.evm.request_faucet(
                address=smart_account.address,
                network="base-sepolia",
                token="eth",
            )

            user_op = await cdp.evm.send_user_operation(
                smart_account=smart_account,
                network="base-sepolia",
                calls=[
                    EncodedCall(
                        to="0x0000000000000000000000000000000000000000",
                        value=0,
                        data="0x",
                    )
                ],
            )

            receipt = await smart_account.wait_for_user_operation(
                user_op_hash=user_op.user_op_hash
            )

            return {
                "smart_account": smart_account.address,
                "user_op_hash": user_op.user_op_hash,
                "status": "confirmed",
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(send_user_operation())
    if result:
        print(f"Smart Account: {result['smart_account']}")
        print(f"UserOp Hash:   {result['user_op_hash']}")
        print(f"Status:        {result['status']}")
    else:
        print("Exercise incomplete - implement send_user_operation()")
