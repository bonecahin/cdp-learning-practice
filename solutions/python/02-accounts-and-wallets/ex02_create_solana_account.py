"""
Exercise 02: Create Solana Account
Module: 02 - Accounts & Wallets

Objective:
    Create a Solana account and compare the address format with EVM accounts.

Instructions:
    1. Create both an EVM and Solana account
    2. Compare the address formats
    3. Note: Solana addresses are base58-encoded, 32-44 characters

Run:
    python exercises/python/02-accounts-and-wallets/ex02_create_solana_account.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


async def create_both_accounts() -> dict | None:
    """Create both EVM and Solana accounts for comparison.

    Returns:
        Dict with 'evm_address' and 'solana_address' keys.
    """
    try:
        async with CdpClient() as cdp:
            evm = await cdp.evm.create_account()
            sol = await cdp.solana.create_account()
            return {
                "evm_address": evm.address,
                "solana_address": sol.address,
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(create_both_accounts())
    if result:
        print("Account Comparison:")
        print(f"  EVM address:    {result['evm_address']}")
        print(f"  EVM format:     0x-prefixed, 42 chars, hex")
        print(f"  Solana address: {result['solana_address']}")
        print(f"  Solana format:  base58, 32-44 chars")
    else:
        print("Exercise incomplete - implement create_both_accounts()")
