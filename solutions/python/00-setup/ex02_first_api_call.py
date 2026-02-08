"""Solution: Exercise 02 - First API Call"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


async def first_api_call() -> str | None:
    async with CdpClient() as cdp:
        account = await cdp.evm.create_account()
        return account.address


if __name__ == "__main__":
    address = asyncio.run(first_api_call())
    if address:
        print("Connected to CDP successfully!")
        print(f"Created EVM account: {address}")
    else:
        print("Exercise incomplete - implement the first_api_call() function")
