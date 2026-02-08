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
from cdp import CdpClient
from web3 import Web3

load_dotenv()


async def send_eth_transfer() -> dict | None:
    """Create two accounts, fund one, and transfer ETH to the other.

    Returns:
        Dict with 'sender', 'receiver', 'tx_hash', 'amount_wei'.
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

            amount = Web3.to_wei("0.0001", "ether")
            tx_hash = await sender.transfer(
                to=receiver.address,
                amount=amount,
                token="eth",
                network="base-sepolia",
            )

            return {
                "sender": sender.address,
                "receiver": receiver.address,
                "tx_hash": tx_hash,
                "amount_wei": str(amount),
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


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
