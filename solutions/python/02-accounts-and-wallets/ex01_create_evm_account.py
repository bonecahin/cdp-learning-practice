"""
Exercise 01: Create EVM Account
Module: 02 - Accounts & Wallets

Objective:
    Create a new EVM account using the CDP SDK, verify it has a valid address,
    and request testnet funds from the faucet.

Instructions:
    1. Create a CdpClient
    2. Create a new EVM account on Base Sepolia
    3. Verify the address starts with 0x and is 42 characters
    4. Request faucet funds for the account

Run:
    python exercises/python/02-accounts-and-wallets/ex01_create_evm_account.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


async def create_evm_account() -> dict | None:
    """Create a new EVM account and request faucet funds.

    Returns:
        Dict with 'address' and 'faucet_requested' keys.
    """
    try:
        async with CdpClient() as cdp:
            account = await cdp.evm.create_account()
            await cdp.evm.request_faucet(
                address=account.address,
                network="base-sepolia",
                token="eth",
            )
            return {"address": account.address, "faucet_requested": True}
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(create_evm_account())
    if result:
        addr = result["address"]
        print(f"Account created: {addr}")
        print(f"Valid EVM address: {addr.startswith('0x') and len(addr) == 42}")
        print(f"Faucet requested: {result['faucet_requested']}")
    else:
        print("Exercise incomplete - implement create_evm_account()")
