"""
Exercise 01: Configure Client
Module: 01 - SDK Fundamentals

Objective:
    Create a properly configured CDP client, verify connectivity,
    and demonstrate the async context manager pattern.

Instructions:
    1. Create a CdpClient using the async context manager
    2. Create an EVM account to verify the client works
    3. Print the account address as confirmation
    4. Create a second account with a custom name

Run:
    python exercises/python/01-sdk-fundamentals/ex01_configure_client.py
"""

import asyncio
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


async def configure_and_verify() -> dict:
    """Configure a CDP client and verify it works.

    Returns:
        Dict with 'default_account' and 'named_account' addresses.
    """
    try:
        async with CdpClient() as cdp:
            account1 = await cdp.evm.create_account()
            account2 = await cdp.evm.create_account(name="sdk-fundamentals-test")
            return {
                "default_account": account1.address,
                "named_account": account2.address,
            }
    except Exception as e:
        print(f"Error configuring client: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(configure_and_verify())
    if result:
        print("Client configured successfully!")
        print(f"  Default account: {result['default_account']}")
        print(f"  Named account:   {result['named_account']}")
    else:
        print("Exercise incomplete - implement configure_and_verify()")
