"""
Exercise 01: Request Faucet Funds
Module: 03 - Transactions & Transfers

Objective:
    Create an account, request testnet ETH from the faucet, and verify the balance.

Run:
    python exercises/python/03-transactions-and-transfers/ex01_faucet_funds.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


async def fund_account() -> dict | None:
    """Create an account and fund it via the faucet.

    Returns:
        Dict with 'address', 'faucet_tx_hash', and 'balances'.
    """
    try:
        async with CdpClient() as cdp:
            account = await cdp.evm.create_account()
            faucet = await cdp.evm.request_faucet(
                address=account.address,
                network="base-sepolia",
                token="eth",
            )
            balances = await account.list_token_balances(network="base-sepolia")
            return {
                "address": account.address,
                "faucet_tx_hash": faucet.transaction_hash,
                "balances": [str(b) for b in balances],
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(fund_account())
    if result:
        print(f"Account:    {result['address']}")
        print(f"Faucet TX:  {result['faucet_tx_hash']}")
        print(f"Balances:   {result['balances']}")
    else:
        print("Exercise incomplete - implement fund_account()")
