"""
Exercise 04: Account Policies
Module: 02 - Accounts & Wallets

Objective:
    Create and manage transaction policies for CDP accounts.
    Policies restrict what transactions an account can sign.

Instructions:
    1. Create a project-level policy with value limits
    2. Create an account (project-scoped policies apply to all accounts)
    3. List existing policies to verify creation

Run:
    python exercises/python/02-accounts-and-wallets/ex04_account_policies.py
"""
from __future__ import annotations


import asyncio
from dotenv import load_dotenv
from cdp import CdpClient
from cdp.policies.policy_models import (
    CreatePolicyOptions,
    SignEvmTransactionRule,
    EthValueCriterion,
)

load_dotenv()


async def create_policy_and_account() -> dict | None:
    """Create a policy and bind it to a new account.

    Returns:
        Dict with 'policy_id', 'account_address', 'policy_description' keys.
    """
    try:
        async with CdpClient() as cdp:
            policy = await cdp.policies.create_policy(
                policy=CreatePolicyOptions(
                    scope="project",
                    description="Learning exercise - limit to 0.01 ETH",
                    rules=[
                        SignEvmTransactionRule(
                            action="accept",
                            criteria=[
                                EthValueCriterion(
                                    ethValue="10000000000000000",
                                    operator="<=",
                                )
                            ],
                        )
                    ],
                )
            )
            account = await cdp.evm.create_account()
            policies = await cdp.policies.list_policies(scope="project")
            return {
                "policy_id": policy.id,
                "account_address": account.address,
                "policy_description": policy.description,
                "total_policies": len(policies),
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(create_policy_and_account())
    if result:
        print(f"Policy created:  {result['policy_id']}")
        print(f"Description:     {result['policy_description']}")
        print(f"Bound account:   {result['account_address']}")
    else:
        print("Exercise incomplete - implement create_policy_and_account()")
