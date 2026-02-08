"""
Exercise: Transaction History
Module: 11 - Data API & Webhooks
Difficulty: Intermediate

Objective:
    Query and display transaction history for an account.

Instructions:
    1. Create accounts and perform some transactions
    2. Query the transaction history
    3. Format the results

Hints:
    - After transfers, query account activities
    - Transaction data includes hash, from, to, value, status

Docs:
    https://docs.cdp.coinbase.com/data/get-started/overview
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv

load_dotenv()


async def create_transaction_history():
    """Create accounts, perform transfers, and build transaction records.

    Returns:
        List of transaction dicts with hash, from, to, value. Or None.
    """
    # TODO: Initialize CdpClient
    # TODO: Create sender and receiver accounts
    # TODO: Fund sender from faucet
    # TODO: Perform a transfer
    # TODO: Record the transaction: {"hash": tx_hash, "from": sender.address,
    #           "to": receiver.address, "value": "0.0001 ETH", "status": "sent"}
    # TODO: Return list of transaction records
    pass


def format_transaction_report(transactions: list[dict]) -> str:
    """Format transaction history into a readable report.

    Args:
        transactions: List of transaction dicts.

    Returns:
        Formatted report string, or None.
    """
    # TODO: Format each transaction into a readable line
    # TODO: Include total transaction count
    # TODO: Return the formatted report string
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    async def main():
        txs = await create_transaction_history()
        if txs:
            report = format_transaction_report(txs)
            if report:
                print(report)
        else:
            print("Exercise incomplete")
    asyncio.run(main())
