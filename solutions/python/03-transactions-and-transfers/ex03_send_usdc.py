"""
Exercise 03: Send USDC
Module: 03 - Transactions & Transfers

Objective:
    Transfer USDC (ERC-20) tokens between accounts.
    USDC uses 6 decimal places, unlike ETH's 18.

Run:
    python exercises/python/03-transactions-and-transfers/ex03_send_usdc.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient, parse_units

load_dotenv()


async def send_usdc_transfer() -> dict | None:
    """Transfer USDC between two accounts.

    Returns:
        Dict with 'sender', 'receiver', 'tx_hash', 'amount_usdc'.
    """
    try:
        async with CdpClient() as cdp:
            sender = await cdp.evm.create_account()
            receiver = await cdp.evm.create_account()

            await cdp.evm.request_faucet(
                address=sender.address,
                network="base-sepolia",
                token="usdc",
            )

            tx_hash = await sender.transfer(
                to=receiver.address,
                amount=parse_units("0.50", 6),  # 0.50 USDC, 6 decimal places
                token="usdc",
                network="base-sepolia",
            )

            return {
                "sender": sender.address,
                "receiver": receiver.address,
                "tx_hash": tx_hash,
                "amount_usdc": "0.50",
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(send_usdc_transfer())
    if result:
        print(f"Sender:   {result['sender']}")
        print(f"Receiver: {result['receiver']}")
        print(f"TX Hash:  {result['tx_hash']}")
        print(f"Amount:   {result['amount_usdc']} USDC")
    else:
        print("Exercise incomplete - implement send_usdc_transfer()")
