"""
Exercise 03: Async Patterns
Module: 01 - SDK Fundamentals

Objective:
    Work with async operations, concurrent requests, and proper resource cleanup.
    Learn to use asyncio.gather for parallel CDP operations.

Instructions:
    1. Create multiple EVM accounts concurrently using asyncio.gather
    2. Demonstrate sequential vs concurrent performance difference
    3. Use the get_or_create pattern for idempotent account creation

Run:
    python exercises/python/01-sdk-fundamentals/ex03_async_patterns.py
"""
from __future__ import annotations


import asyncio
import time
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


async def create_accounts_sequential(count: int) -> list[str]:
    """Create multiple EVM accounts sequentially.

    Args:
        count: Number of accounts to create.

    Returns:
        List of account addresses.
    """
    async with CdpClient() as cdp:
        addresses = []
        for _ in range(count):
            account = await cdp.evm.create_account()
            addresses.append(account.address)
        return addresses


async def create_accounts_concurrent(count: int) -> list[str]:
    """Create multiple EVM accounts concurrently using asyncio.gather.

    Args:
        count: Number of accounts to create.

    Returns:
        List of account addresses.
    """
    async with CdpClient() as cdp:
        tasks = [cdp.evm.create_account() for _ in range(count)]
        accounts = await asyncio.gather(*tasks)
        return [account.address for account in accounts]


async def idempotent_account(name: str) -> str:
    """Demonstrate the get_or_create pattern.

    Calling this multiple times with the same name returns the same account.

    Args:
        name: The account name.

    Returns:
        The account address.
    """
    async with CdpClient() as cdp:
        account = await cdp.evm.get_or_create_account(name=name)
        return account.address


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    async def main():
        count = 3

        print(f"Creating {count} accounts sequentially...")
        start = time.time()
        seq_addrs = await create_accounts_sequential(count)
        seq_time = time.time() - start

        print(f"Creating {count} accounts concurrently...")
        start = time.time()
        conc_addrs = await create_accounts_concurrent(count)
        conc_time = time.time() - start

        if seq_addrs and conc_addrs:
            print(f"\nSequential: {seq_time:.2f}s for {len(seq_addrs)} accounts")
            print(f"Concurrent: {conc_time:.2f}s for {len(conc_addrs)} accounts")
            print(f"Speedup: {seq_time / conc_time:.1f}x")

            print("\nTesting get_or_create idempotency...")
            addr1 = await idempotent_account("idempotent-test")
            addr2 = await idempotent_account("idempotent-test")
            if addr1 and addr2:
                print(f"Same address returned: {addr1 == addr2}")
        else:
            print("Exercise incomplete - implement the functions above")

    asyncio.run(main())
