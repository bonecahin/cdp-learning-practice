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
from cdp import CdpClient
from web3 import Web3

load_dotenv()


async def create_transaction_history():
    """Create accounts, perform transfers, and build transaction records.

    Returns:
        List of transaction dicts with hash, from, to, value. Or None.
    """
    try:
        async with CdpClient() as cdp:
            sender = await cdp.evm.create_account()
            receiver = await cdp.evm.create_account()

            await cdp.evm.request_faucet(
                address=sender.address,
                network="base-sepolia",
                token="eth",
            )

            tx_hash = await sender.transfer(
                to=receiver.address,
                amount=Web3.to_wei("0.0001", "ether"),
                token="eth",
                network="base-sepolia",
            )

            return [
                {
                    "hash": tx_hash,
                    "from": sender.address,
                    "to": receiver.address,
                    "value": "0.0001 ETH",
                    "status": "sent",
                }
            ]
    except Exception as e:
        print(f"Error: {e}")
        return None


def format_transaction_report(transactions: list[dict]) -> str:
    """Format transaction history into a readable report.

    Args:
        transactions: List of transaction dicts.

    Returns:
        Formatted report string, or None.
    """
    if not transactions:
        return "No transactions found."

    lines = ["Transaction History", "=" * 60]
    for i, tx in enumerate(transactions, 1):
        lines.append(f"  #{i}")
        lines.append(f"    Hash:   {tx['hash']}")
        lines.append(f"    From:   {tx['from']}")
        lines.append(f"    To:     {tx['to']}")
        lines.append(f"    Value:  {tx['value']}")
        lines.append(f"    Status: {tx['status']}")
    lines.append("=" * 60)
    lines.append(f"Total transactions: {len(transactions)}")
    return "\n".join(lines)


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
