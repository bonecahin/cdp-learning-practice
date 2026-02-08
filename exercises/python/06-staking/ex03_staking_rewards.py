"""
Exercise: Staking Rewards
Module: 06 - Staking
Difficulty: Intermediate

Objective:
    Query and display staking rewards data.

Instructions:
    1. Understand the staking rewards data model
    2. Build a rewards query request
    3. Format and display rewards information

Hints:
    - Rewards data includes: date, amount, validator, network
    - Real rewards queries use the Staking API REST endpoints
    - This exercise focuses on data modeling and formatting

Docs:
    https://docs.cdp.coinbase.com/staking/staking-api/introduction/welcome
"""
from __future__ import annotations


import asyncio
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()


async def build_rewards_query(address: str, days: int = 30):
    """Build a staking rewards query for the given address.

    Args:
        address: The staker's EVM address.
        days: Number of days to query rewards for.

    Returns:
        Dict with query parameters and expected response structure, or None.
    """
    # TODO: Calculate the date range
    # TODO: Build the query dict:
    #   {"staker_address": address,
    #    "network": "ethereum",
    #    "start_date": (datetime.now() - timedelta(days=days)).isoformat(),
    #    "end_date": datetime.now().isoformat(),
    #    "fields": ["date", "amount", "validator", "status"]}
    pass


def format_rewards_report(rewards_data: list[dict]) -> str:
    """Format a list of rewards into a readable report.

    Args:
        rewards_data: List of reward dicts with date, amount, validator keys.

    Returns:
        Formatted string report.
    """
    # TODO: Format each reward entry into a readable line
    # TODO: Calculate total rewards
    # TODO: Return a multi-line string report
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    async def main():
        from cdp import CdpClient
        async with CdpClient() as cdp:
            account = await cdp.evm.create_account()
            query = await build_rewards_query(account.address, days=30)
            if query:
                print(f"Rewards query for {query['staker_address']}:")
                print(f"  Period: {query['start_date'][:10]} to {query['end_date'][:10]}")

                # Example rewards data for formatting
                sample_rewards = [
                    {"date": "2025-01-15", "amount": "0.0012", "validator": "Coinbase", "status": "claimed"},
                    {"date": "2025-01-16", "amount": "0.0013", "validator": "Coinbase", "status": "claimed"},
                ]
                report = format_rewards_report(sample_rewards)
                if report:
                    print(f"\nSample Report:\n{report}")
    asyncio.run(main())
