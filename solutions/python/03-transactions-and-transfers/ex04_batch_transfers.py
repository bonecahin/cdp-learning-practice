"""
Exercise 04: Batch Transfers
Module: 03 - Transactions & Transfers

Objective:
    Send multiple transfers concurrently and track all transaction hashes.

Run:
    python exercises/python/03-transactions-and-transfers/ex04_batch_transfers.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient
from web3 import Web3

load_dotenv()


async def batch_transfers(recipient_count: int = 3) -> dict | None:
    """Create multiple recipients and send ETH to each concurrently.

    Args:
        recipient_count: Number of recipients to create and fund.

    Returns:
        Dict with 'sender', 'recipients' (list), 'tx_hashes' (list).
    """
    try:
        async with CdpClient() as cdp:
            sender = await cdp.evm.create_account()

            await cdp.evm.request_faucet(
                address=sender.address,
                network="base-sepolia",
                token="eth",
            )

            recipients = []
            for _ in range(recipient_count):
                r = await cdp.evm.create_account()
                recipients.append(r)

            transfers = [
                sender.transfer(
                    to=r.address,
                    amount=Web3.to_wei("0.00001", "ether"),
                    token="eth",
                    network="base-sepolia",
                )
                for r in recipients
            ]
            tx_hashes = await asyncio.gather(*transfers)

            return {
                "sender": sender.address,
                "recipients": [r.address for r in recipients],
                "tx_hashes": list(tx_hashes),
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(batch_transfers())
    if result:
        print(f"Sender: {result['sender']}")
        print(f"Recipients ({len(result['recipients'])}):")
        for i, (addr, tx) in enumerate(zip(result["recipients"], result["tx_hashes"])):
            print(f"  {i+1}. {addr} -> TX: {tx}")
    else:
        print("Exercise incomplete - implement batch_transfers()")
