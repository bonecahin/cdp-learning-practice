"""
Exercise 02: Send ETH
Module: 03 - Transactions & Transfers

Objective:
    Transfer ETH between two accounts you control on Base Sepolia.

Run:
    python exercises/python/03-transactions-and-transfers/ex02_send_eth.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv

load_dotenv()


async def send_eth_transfer() -> dict | None:
    """Create two accounts, fund one, and transfer ETH to the other.

    Returns:
        Dict with 'sender', 'receiver', 'tx_hash', 'amount_wei'.
    """
    # TODO: Import CdpClient from cdp
    # TODO: from web3 import Web3
    # TODO: Create sender and receiver accounts
    # TODO: Fund sender via faucet
    # TODO: Transfer ETH:
    #   tx_hash = await sender.transfer(
    #       to=receiver.address,
    #       amount=Web3.to_wei("0.0001", "ether"),
    #       token="eth",
    #       network="base-sepolia",
    #   )
    # TODO: Return {"sender": sender.address, "receiver": receiver.address,
    #               "tx_hash": tx_hash, "amount_wei": str(Web3.to_wei("0.0001", "ether"))}
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(send_eth_transfer())
    if result:
        print(f"Sender:   {result['sender']}")
        print(f"Receiver: {result['receiver']}")
        print(f"TX Hash:  {result['tx_hash']}")
        print(f"Amount:   {result['amount_wei']} wei")
        print(f"Explorer: https://sepolia.basescan.org/tx/{result['tx_hash']}")
    else:
        print("Exercise incomplete - implement send_eth_transfer()")
