"""
Exercise 02: First API Call
Module: 00 - Setup

Objective:
    Create a CDP client, connect to the API, and create your first EVM account.

Instructions:
    1. Load environment variables from .env
    2. Create a CdpClient using async context manager
    3. Create an EVM account
    4. Return the account address

Run:
    python exercises/python/00-setup/ex02_first_api_call.py

Expected Output:
    Connected to CDP successfully!
    Created EVM account: 0x... (42-character hex address)

Docs:
    https://coinbase.github.io/cdp-sdk/python/
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv

load_dotenv()


async def first_api_call() -> str | None:
    """Create a CDP client and make your first API call.

    Returns:
        The address of the newly created EVM account, or None if not implemented.
    """
    # TODO: Import CdpClient from cdp
    # TODO: Create a CdpClient using 'async with CdpClient() as cdp:'
    # TODO: Create an EVM account: account = await cdp.evm.create_account()
    # TODO: Return account.address
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    address = asyncio.run(first_api_call())
    if address:
        print("Connected to CDP successfully!")
        print(f"Created EVM account: {address}")
    else:
        print("Exercise incomplete - implement the first_api_call() function")
