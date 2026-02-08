"""
Exercise 03: Import & Export Accounts
Module: 02 - Accounts & Wallets

Objective:
    Import an existing private key into CDP, then export it to verify roundtrip.

Instructions:
    1. Create a new account and export its private key
    2. Import that key under a different name
    3. Verify both accounts have the same address

Run:
    python exercises/python/02-accounts-and-wallets/ex03_import_account.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


async def roundtrip_key() -> dict | None:
    """Demonstrate import/export roundtrip for EVM accounts.

    Returns:
        Dict with 'original_address', 'imported_address', 'keys_match' keys.
    """
    try:
        async with CdpClient() as cdp:
            original = await cdp.evm.create_account(name="original-account")
            key = await cdp.evm.export_account(name="original-account")
            imported = await cdp.evm.import_account(
                private_key=key, name="imported-copy"
            )
            keys_match = original.address == imported.address
            return {
                "original_address": original.address,
                "imported_address": imported.address,
                "keys_match": keys_match,
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(roundtrip_key())
    if result:
        print(f"Original:  {result['original_address']}")
        print(f"Imported:  {result['imported_address']}")
        print(f"Match:     {result['keys_match']}")
    else:
        print("Exercise incomplete - implement roundtrip_key()")
