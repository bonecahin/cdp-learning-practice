"""
Exercise: Stake ETH
Module: 06 - Staking
Difficulty: Intermediate

Objective:
    Build and understand an ETH staking operation.

Instructions:
    1. Create an account that would be used for staking
    2. Understand the staking operation flow (context -> build -> sign -> broadcast)
    3. Build a mock staking request to understand the data model

Hints:
    - Staking operations follow: get context -> build operation -> sign -> broadcast
    - Real staking requires mainnet ETH
    - This exercise focuses on understanding the workflow

Docs:
    https://docs.cdp.coinbase.com/staking/staking-api/introduction/welcome
"""

import asyncio
from dotenv import load_dotenv

load_dotenv()


async def build_staking_request(address: str, amount_eth: str = "0.1"):
    """Build a staking request payload (educational - not executed).

    Args:
        address: The EVM address to stake from.
        amount_eth: Amount of ETH to stake.

    Returns:
        Dict representing the staking request structure, or None.
    """
    # TODO: Build a staking request dict that represents what would be sent:
    # TODO: Return {
    #   "action": "stake",
    #   "network": "ethereum",
    #   "staker_address": address,
    #   "amount": amount_eth,
    #   "staking_type": "shared",
    #   "workflow_steps": ["get_context", "build_operation", "sign", "broadcast"],
    #   "status": "built"
    # }
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    async def main():
        from cdp import CdpClient
        async with CdpClient() as cdp:
            account = await cdp.evm.create_account()
            request = await build_staking_request(account.address)
            if request:
                print(f"Staking request for {request['staker_address']}:")
                print(f"  Action: {request['action']}")
                print(f"  Amount: {request['amount']} ETH")
                print(f"  Steps: {' -> '.join(request['workflow_steps'])}")
    asyncio.run(main())
