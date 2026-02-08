# Module 06: Staking

## Prerequisites

- Completed Lessons 01-05 (SDK setup, accounts, transactions, token operations, smart accounts)
- Understanding of proof-of-stake consensus mechanisms
- Familiarity with REST APIs and async HTTP requests in Python

---

## Overview

The CDP Staking API provides programmatic access to staking operations for Ethereum (ETH) and Solana (SOL). Staking lets you earn protocol rewards by locking tokens to support network validation.

**Important architectural note:** The Staking API is a separate CDP service with dedicated SDKs for TypeScript and Go. The Python CDP SDK (`cdp` package) does not include native staking methods. For Python, you interact with the Staking API through:

1. **REST API calls** using an HTTP client like `httpx`
2. **AgentKit staking actions** if you are building AI agent workflows

This lesson covers the conceptual model, REST API integration patterns, and reward tracking.

---

## Staking Models

### Ethereum Staking

CDP supports two ETH staking models:

| Model | Minimum | Validator | Rewards |
|-------|---------|-----------|---------|
| **Shared ETH Staking** | No minimum | Coinbase-operated shared validators | ~3-4% APY, compounding |
| **Dedicated ETH Staking** | 32 ETH | Dedicated validator per stake | ~3-4% APY, direct rewards |

**Shared staking** is appropriate for most use cases. Your ETH is pooled with other stakers into shared validators. You receive a liquid staking token (cbETH or similar) representing your stake and accrued rewards.

**Dedicated staking** provisions a full validator (requires exactly 32 ETH). You retain full control over the validator and receive rewards directly. This model is suited for institutional or high-value stakers.

### Solana Staking

| Property | Details |
|----------|---------|
| Minimum | ~0.01 SOL (network minimum) |
| Validators | You select a validator from the active set |
| Rewards | ~6-8% APY, distributed per epoch (~2-3 days) |
| Unstaking | Subject to a cooldown period (~2-3 days) |

SOL staking creates a stake account delegated to your chosen validator. Rewards accrue per epoch and must be explicitly withdrawn or re-delegated.

---

## The Staking API Workflow

All staking operations follow a three-phase pattern:

```
1. Context  -->  2. Build Operation  -->  3. Broadcast
```

### Phase 1: Get Staking Context

Retrieve network-specific information needed to construct a staking operation, including current validator sets, minimum amounts, and fee structures.

### Phase 2: Build the Staking Operation

Submit your staking intent (amount, validator, action type) and receive back unsigned transactions or messages to sign.

### Phase 3: Sign and Broadcast

Sign the transactions with your private key and broadcast them to the network through the Staking API.

---

## REST API Integration with Python

Since the Staking API does not have a native Python SDK, we use `httpx` for async HTTP requests. All endpoints require CDP API key authentication.

### Setup

```python
import httpx
import asyncio
import json
from datetime import datetime

CDP_API_BASE = "https://api.developer.coinbase.com/staking/v1"

# Authentication headers -- use your CDP API credentials
# In production, use proper JWT/API key signing as described in CDP docs
HEADERS = {
    "Content-Type": "application/json",
    "Authorization": "Bearer YOUR_CDP_API_TOKEN"
}
```

### Viewing Staking Context

```python
async def get_staking_context(
    network: str,
    address: str
) -> dict:
    """
    Retrieve staking context for a given address and network.

    The context includes current staking parameters, available validators,
    minimum/maximum amounts, and the address's existing staking positions.
    """
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{CDP_API_BASE}/context",
            headers=HEADERS,
            json={
                "network": network,
                "address": address
            }
        )
        response.raise_for_status()
        return response.json()

async def main():
    # Ethereum staking context
    eth_context = await get_staking_context(
        network="ethereum-mainnet",
        address="0xYourEthereumAddress"
    )
    print(json.dumps(eth_context, indent=2))

    # Solana staking context
    sol_context = await get_staking_context(
        network="solana-mainnet",
        address="YourSolanaPublicKey"
    )
    print(json.dumps(sol_context, indent=2))

asyncio.run(main())
```

The context response includes fields such as:

| Field | Description |
|-------|-------------|
| `current_staked_balance` | Amount currently staked |
| `available_balance` | Balance available for staking |
| `validators` | List of available validators (SOL) |
| `min_stake_amount` | Minimum staking amount |
| `reward_rate` | Current estimated APY |

### Building a Staking Operation

```python
async def build_stake_operation(
    network: str,
    address: str,
    amount: str,
    action: str = "stake",
    validator: str | None = None
) -> dict:
    """
    Build an unsigned staking operation.

    Args:
        network: Target network (e.g., "ethereum-mainnet", "solana-mainnet")
        address: Staker's address
        amount: Amount to stake in the native token's smallest unit
        action: One of "stake", "unstake", "claim_rewards"
        validator: Validator address (required for SOL, optional for ETH)

    Returns:
        Operation object containing unsigned transactions to sign
    """
    payload = {
        "network": network,
        "address": address,
        "action": action,
        "amount": amount
    }

    if validator:
        payload["validator"] = validator

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{CDP_API_BASE}/operations",
            headers=HEADERS,
            json=payload
        )
        response.raise_for_status()
        return response.json()
```

The response contains one or more unsigned transactions:

```json
{
  "operation_id": "op_abc123",
  "status": "pending_signing",
  "transactions": [
    {
      "transaction_id": "tx_001",
      "unsigned_payload": "0x...",
      "network": "ethereum-mainnet",
      "status": "pending_signing"
    }
  ]
}
```

### Signing and Broadcasting

After building the operation, sign each transaction and submit the signatures:

```python
async def broadcast_operation(
    operation_id: str,
    signed_transactions: list[dict]
) -> dict:
    """
    Broadcast signed staking transactions.

    Args:
        operation_id: The operation ID from the build step
        signed_transactions: List of dicts with transaction_id and signed_payload

    Returns:
        Updated operation status
    """
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{CDP_API_BASE}/operations/{operation_id}/broadcast",
            headers=HEADERS,
            json={
                "signed_transactions": signed_transactions
            }
        )
        response.raise_for_status()
        return response.json()
```

### Full Staking Flow Example (Ethereum)

```python
import asyncio
import httpx
import json

CDP_API_BASE = "https://api.developer.coinbase.com/staking/v1"
HEADERS = {
    "Content-Type": "application/json",
    "Authorization": "Bearer YOUR_CDP_API_TOKEN"
}

async def stake_eth(address: str, amount_wei: str):
    async with httpx.AsyncClient(timeout=60.0) as client:
        # Step 1: Get staking context
        ctx_response = await client.post(
            f"{CDP_API_BASE}/context",
            headers=HEADERS,
            json={"network": "ethereum-mainnet", "address": address}
        )
        ctx_response.raise_for_status()
        context = ctx_response.json()

        print(f"Current staked: {context.get('current_staked_balance', '0')}")
        print(f"Available: {context.get('available_balance', '0')}")

        # Step 2: Build the stake operation
        op_response = await client.post(
            f"{CDP_API_BASE}/operations",
            headers=HEADERS,
            json={
                "network": "ethereum-mainnet",
                "address": address,
                "action": "stake",
                "amount": amount_wei
            }
        )
        op_response.raise_for_status()
        operation = op_response.json()

        operation_id = operation["operation_id"]
        print(f"Operation ID: {operation_id}")

        # Step 3: Sign each unsigned transaction
        signed_txs = []
        for tx in operation["transactions"]:
            unsigned_payload = tx["unsigned_payload"]

            # Sign the payload with your private key
            # This is application-specific -- use your signing infrastructure
            signed_payload = sign_transaction(unsigned_payload)  # your implementation

            signed_txs.append({
                "transaction_id": tx["transaction_id"],
                "signed_payload": signed_payload
            })

        # Step 4: Broadcast
        broadcast_response = await client.post(
            f"{CDP_API_BASE}/operations/{operation_id}/broadcast",
            headers=HEADERS,
            json={"signed_transactions": signed_txs}
        )
        broadcast_response.raise_for_status()
        result = broadcast_response.json()

        print(f"Broadcast status: {result['status']}")
        return result

asyncio.run(stake_eth("0xYourAddress", "1000000000000000000"))  # 1 ETH
```

### Full Staking Flow Example (Solana)

```python
async def stake_sol(address: str, amount_lamports: str, validator: str):
    async with httpx.AsyncClient(timeout=60.0) as client:
        # Step 1: Context
        ctx = await client.post(
            f"{CDP_API_BASE}/context",
            headers=HEADERS,
            json={"network": "solana-mainnet", "address": address}
        )
        ctx.raise_for_status()
        context = ctx.json()

        print(f"Available SOL: {context.get('available_balance', '0')}")

        # Step 2: Build with validator selection
        op = await client.post(
            f"{CDP_API_BASE}/operations",
            headers=HEADERS,
            json={
                "network": "solana-mainnet",
                "address": address,
                "action": "stake",
                "amount": amount_lamports,
                "validator": validator
            }
        )
        op.raise_for_status()
        operation = op.json()

        print(f"Operation: {operation['operation_id']}")
        print(f"Transactions to sign: {len(operation['transactions'])}")

        # Step 3: Sign and broadcast (same pattern as ETH)
        signed_txs = []
        for tx in operation["transactions"]:
            signed_payload = sign_solana_transaction(tx["unsigned_payload"])
            signed_txs.append({
                "transaction_id": tx["transaction_id"],
                "signed_payload": signed_payload
            })

        result_response = await client.post(
            f"{CDP_API_BASE}/operations/{operation['operation_id']}/broadcast",
            headers=HEADERS,
            json={"signed_transactions": signed_txs}
        )
        result_response.raise_for_status()
        return result_response.json()

# Example: Stake 1 SOL to a specific validator
asyncio.run(stake_sol(
    address="YourSolanaPubkey",
    amount_lamports="1000000000",  # 1 SOL = 1e9 lamports
    validator="ValidatorPubkeyHere"
))
```

---

## Monitoring Operation Status

Staking operations are not instantaneous. ETH staking may take minutes to hours depending on network conditions. SOL staking activates at the next epoch boundary (up to ~2-3 days).

```python
async def poll_operation_status(
    operation_id: str,
    poll_interval: float = 10.0,
    max_attempts: int = 60
) -> dict:
    """
    Poll a staking operation until it reaches a terminal state.

    Terminal states: "completed", "failed"
    """
    async with httpx.AsyncClient() as client:
        for attempt in range(max_attempts):
            response = await client.get(
                f"{CDP_API_BASE}/operations/{operation_id}",
                headers=HEADERS
            )
            response.raise_for_status()
            operation = response.json()

            status = operation["status"]
            print(f"[Attempt {attempt + 1}] Status: {status}")

            if status in ("completed", "failed"):
                return operation

            await asyncio.sleep(poll_interval)

    raise TimeoutError(
        f"Operation {operation_id} did not complete after "
        f"{max_attempts * poll_interval} seconds"
    )
```

---

## Staking Rewards Tracking

The Staking API provides endpoints for querying historical and accrued rewards.

### Querying Reward History

```python
async def get_staking_rewards(
    network: str,
    address: str,
    start_date: str | None = None,
    end_date: str | None = None
) -> dict:
    """
    Query staking rewards for an address.

    Args:
        network: Target network
        address: Staker's address
        start_date: ISO 8601 date string (e.g., "2025-01-01")
        end_date: ISO 8601 date string (e.g., "2025-12-31")

    Returns:
        Rewards data including amounts, dates, and validator info
    """
    params = {
        "network": network,
        "address": address
    }
    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date

    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{CDP_API_BASE}/rewards",
            headers=HEADERS,
            params=params
        )
        response.raise_for_status()
        return response.json()

async def print_rewards_summary():
    rewards = await get_staking_rewards(
        network="ethereum-mainnet",
        address="0xYourAddress",
        start_date="2025-01-01",
        end_date="2025-12-31"
    )

    total_rewards = sum(
        float(r["amount"]) for r in rewards.get("rewards", [])
    )
    print(f"Total rewards earned: {total_rewards} ETH")
    print(f"Number of reward events: {len(rewards.get('rewards', []))}")

    for reward in rewards.get("rewards", []):
        print(f"  {reward['date']}: {reward['amount']} ETH "
              f"(validator: {reward.get('validator', 'shared')})")

asyncio.run(print_rewards_summary())
```

### Rewards Data Structure

A typical rewards response contains:

```json
{
  "rewards": [
    {
      "date": "2025-06-15",
      "amount": "0.000123",
      "currency": "ETH",
      "validator": "0xValidatorAddress",
      "epoch": 250000,
      "annual_yield_pct": "3.45"
    }
  ],
  "total_rewards": "0.045678",
  "period_start": "2025-01-01",
  "period_end": "2025-12-31"
}
```

### Aggregating Rewards for Reporting

```python
from collections import defaultdict
from decimal import Decimal

async def monthly_rewards_report(network: str, address: str, year: int):
    """Generate a monthly breakdown of staking rewards."""
    rewards_data = await get_staking_rewards(
        network=network,
        address=address,
        start_date=f"{year}-01-01",
        end_date=f"{year}-12-31"
    )

    monthly_totals = defaultdict(Decimal)
    for reward in rewards_data.get("rewards", []):
        month = reward["date"][:7]  # "2025-06"
        monthly_totals[month] += Decimal(reward["amount"])

    print(f"Monthly Staking Rewards Report ({year})")
    print("-" * 40)
    annual_total = Decimal("0")
    for month in sorted(monthly_totals):
        amount = monthly_totals[month]
        annual_total += amount
        print(f"  {month}: {amount:.6f} {rewards_data['rewards'][0]['currency']}")

    print("-" * 40)
    print(f"  Total:   {annual_total:.6f}")

asyncio.run(monthly_rewards_report("ethereum-mainnet", "0xYourAddress", 2025))
```

---

## Unstaking

Unstaking follows the same three-phase workflow (context, build, broadcast) but with `action: "unstake"`.

### ETH Unstaking

```python
async def unstake_eth(address: str, amount_wei: str):
    async with httpx.AsyncClient(timeout=60.0) as client:
        operation = await client.post(
            f"{CDP_API_BASE}/operations",
            headers=HEADERS,
            json={
                "network": "ethereum-mainnet",
                "address": address,
                "action": "unstake",
                "amount": amount_wei
            }
        )
        operation.raise_for_status()
        op_data = operation.json()

        print(f"Unstake operation: {op_data['operation_id']}")
        print(f"Transactions to sign: {len(op_data['transactions'])}")
        # Sign and broadcast as before...
        return op_data
```

**ETH unstaking timing:**

- Shared staking: Withdrawal requests enter a queue. Processing time depends on the exit queue length (hours to days).
- Dedicated staking: Validator exit takes ~27 hours minimum, plus the withdrawal queue.

### SOL Unstaking

SOL unstaking (deactivation) takes effect at the next epoch boundary:

```python
async def unstake_sol(address: str, amount_lamports: str, stake_account: str):
    async with httpx.AsyncClient(timeout=60.0) as client:
        operation = await client.post(
            f"{CDP_API_BASE}/operations",
            headers=HEADERS,
            json={
                "network": "solana-mainnet",
                "address": address,
                "action": "unstake",
                "amount": amount_lamports,
                "stake_account": stake_account
            }
        )
        operation.raise_for_status()
        return operation.json()
```

---

## Processing Time Summary

| Operation | Network | Expected Time |
|-----------|---------|---------------|
| Stake ETH (shared) | Ethereum | Minutes to hours |
| Stake ETH (dedicated) | Ethereum | Hours (validator activation queue) |
| Unstake ETH (shared) | Ethereum | Hours to days (exit queue) |
| Unstake ETH (dedicated) | Ethereum | 27+ hours (exit + withdrawal queue) |
| Stake SOL | Solana | Next epoch boundary (~2-3 days) |
| Unstake SOL | Solana | Next epoch boundary (~2-3 days) |
| Claim SOL rewards | Solana | Immediate (after epoch) |

Always communicate these timelines to end users. Staking is not a synchronous operation.

---

## AgentKit Staking Actions

If you are building AI agents with CDP AgentKit, staking actions are available as tools that agents can invoke. While the full AgentKit setup is outside the scope of this lesson, the relevant actions include:

| Action | Description |
|--------|-------------|
| `stake_eth` | Stake ETH through shared or dedicated staking |
| `unstake_eth` | Initiate ETH unstaking |
| `get_staking_balance` | Query current staked balance |
| `get_staking_rewards` | Query reward history |
| `stake_sol` | Stake SOL to a validator |
| `unstake_sol` | Deactivate a SOL stake account |

These actions wrap the REST API calls described above and handle signing through the AgentKit wallet infrastructure.

---

## Best Practices

1. **Always check staking context first.** The context endpoint tells you available balance, minimum amounts, and current validator status. Do not build operations blindly.

2. **Handle partial failures.** Multi-transaction operations (common in SOL staking) may have some transactions succeed and others fail. Track each transaction's status independently.

3. **Store operation IDs.** Persist operation IDs to your database immediately after creation. If your application crashes between build and broadcast, you can resume.

4. **Respect rate limits.** The Staking API enforces rate limits. Use exponential backoff for polling and batch reward queries by date range rather than making per-day requests.

5. **Test on testnets first.** Use `ethereum-holesky` for ETH staking tests and `solana-devnet` for SOL staking tests before moving to mainnet.

6. **Account for gas costs.** Staking and unstaking are on-chain operations that consume gas. Ensure the signing account has sufficient native tokens for transaction fees.

---

## Exercises

| # | Exercise | File (Python) | File (TypeScript) |
|---|----------|---------------|-------------------|
| 1 | Staking Context | `exercises/python/06-staking/ex01_staking_context.py` | `exercises/typescript/06-staking/ex01-staking-context.ts` |
| 2 | Stake ETH | `exercises/python/06-staking/ex02_stake_eth.py` | `exercises/typescript/06-staking/ex02-stake-eth.ts` |
| 3 | Staking Rewards | `exercises/python/06-staking/ex03_staking_rewards.py` | `exercises/typescript/06-staking/ex03-staking-rewards.ts` |

## Summary

| Concept | Details |
|---------|---------|
| Supported assets | ETH (shared/dedicated), SOL |
| Python integration | REST API via `httpx` (no native Python SDK for staking) |
| Workflow | Context -> Build Operation -> Sign -> Broadcast |
| Reward tracking | Query by address, network, and date range |
| Processing time | Minutes to days depending on network and operation |
| Testnets | `ethereum-holesky`, `solana-devnet` |

## Next Steps

With staking covered, you now have a comprehensive understanding of the CDP platform's core capabilities: account management, transactions, token operations, smart accounts, and staking. Consider exploring:

- **AgentKit** for building AI agents that can autonomously manage crypto operations
- **Webhooks** for real-time notifications on staking events and transaction confirmations
- **Policy Engine** for setting up automated rules and spending limits on your accounts

Proceed to [Module 07: AgentKit Fundamentals](../07-agentkit-fundamentals/README.md) to learn how to build AI agents that interact with blockchains using the CDP AgentKit framework.
