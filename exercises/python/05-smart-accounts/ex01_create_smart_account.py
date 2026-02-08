"""
Exercise 01: Create Smart Account
Module: 05 - Smart Accounts

Objective:
    Create an ERC-4337 smart account (account abstraction) owned by an EOA.

Run:
    python exercises/python/05-smart-accounts/ex01_create_smart_account.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv

load_dotenv()


async def create_smart_account() -> dict | None:
    """Create a smart account and its owner EOA.

    Returns:
        Dict with 'owner_address', 'smart_account_address'.
    """
    # TODO: Import CdpClient from cdp
    # TODO: Create an owner account: owner = await cdp.evm.create_account()
    # TODO: Create a smart account: smart = await cdp.evm.create_smart_account(owner=owner)
    # TODO: Return {"owner_address": owner.address, "smart_account_address": smart.address}
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(create_smart_account())
    if result:
        print(f"Owner (EOA):     {result['owner_address']}")
        print(f"Smart Account:   {result['smart_account_address']}")
        print("Note: Smart accounts are contract addresses, different from the owner EOA")
    else:
        print("Exercise incomplete - implement create_smart_account()")
