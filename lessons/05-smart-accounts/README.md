# Module 05: Smart Accounts

## Prerequisites

- Completed Lessons 01-04 (SDK setup, accounts, transactions, token operations)
- Understanding of Ethereum transaction model (nonces, gas, signatures)
- Familiarity with the distinction between contracts and externally owned accounts

---

## What Is Account Abstraction (ERC-4337)?

Account abstraction decouples the concept of "who pays for gas" and "who authorizes an action" from the rigid model of externally owned accounts. Under ERC-4337, smart contract wallets become first-class citizens that can:

- **Batch multiple calls** into a single atomic operation
- **Sponsor gas** through paymasters so end users pay nothing
- **Define custom validation logic** (multisig, session keys, spending limits)
- **Eliminate the need for users to hold ETH** just to interact with the chain

The ERC-4337 standard introduces several components:

| Component | Role |
|-----------|------|
| **Smart Account** | A smart contract that acts as the user's wallet. Holds assets and executes calls. |
| **User Operation** | A pseudo-transaction signed by the account owner, describing what the smart account should do. |
| **Bundler** | An off-chain service that collects user operations and submits them as regular transactions. |
| **EntryPoint** | A singleton contract that validates and executes user operations on-chain. |
| **Paymaster** | An optional contract that sponsors gas fees on behalf of the smart account. |

The CDP SDK abstracts most of this complexity. You create a smart account, send user operations, and optionally attach a paymaster -- the SDK handles bundler interaction, EntryPoint calls, and operation formatting.

---

## EOA vs Smart Account

| Property | EOA (Externally Owned Account) | Smart Account |
|----------|-------------------------------|---------------|
| Controlled by | Private key | Smart contract (owned by an EOA) |
| Address derivation | From public key | Deterministic from owner + factory + salt |
| Transaction type | Standard Ethereum transactions | User operations (ERC-4337) |
| Gas payment | Always from the EOA's ETH balance | From the smart account's balance, or sponsored by a paymaster |
| Batching | One call per transaction | Multiple calls per user operation |
| Upgradability | None | Contract logic can be upgraded (if designed for it) |
| Recovery | Lost key = lost account | Custom recovery logic possible |

In the CDP SDK:

- `cdp.evm.create_account()` creates an **EOA**
- `cdp.evm.create_smart_account(owner=...)` creates a **Smart Account** owned by that EOA

The owner EOA signs user operations. The smart account executes them on-chain. The owner never needs to hold ETH itself if a paymaster is used.

---

## Creating Smart Accounts

### Basic Creation

```python
import asyncio
from cdp import CdpClient

async def create_smart_account():
    async with CdpClient() as cdp:
        # Step 1: Create an EOA to act as the owner
        owner = await cdp.evm.create_account()
        print(f"Owner EOA: {owner.address}")

        # Step 2: Create a smart account owned by the EOA
        smart_account = await cdp.evm.create_smart_account(owner=owner)
        print(f"Smart Account: {smart_account.address}")

asyncio.run(create_smart_account())
```

The smart account address is deterministically derived from the owner's address. Calling `create_smart_account` with the same owner will always produce the same smart account address. The on-chain contract is deployed lazily -- it is created during the first user operation.

### Idempotent Creation with Names

For production applications, use `get_or_create_smart_account` to ensure you always retrieve the same smart account across sessions:

```python
import asyncio
from cdp import CdpClient

async def get_or_create():
    async with CdpClient() as cdp:
        owner = await cdp.evm.get_or_create_account(name="primary-owner")

        smart_account = await cdp.evm.get_or_create_smart_account(
            name="MySmartAccount",
            owner=owner
        )
        print(f"Smart Account: {smart_account.address}")

        # Calling again with the same name returns the same smart account
        same_account = await cdp.evm.get_or_create_smart_account(
            name="MySmartAccount",
            owner=owner
        )
        assert smart_account.address == same_account.address

asyncio.run(get_or_create())
```

Naming both the owner and the smart account makes your code idempotent and safe to re-run.

---

## Sending User Operations

User operations are the smart account equivalent of transactions. Instead of calling `send_transaction`, you call `send_user_operation` with an array of calls to execute.

### Single Call

```python
import asyncio
from cdp import CdpClient
from cdp.evm_call_types import EncodedCall

async def send_single_call():
    async with CdpClient() as cdp:
        owner = await cdp.evm.get_or_create_account(name="owner")
        smart_account = await cdp.evm.get_or_create_smart_account(
            name="ops-account",
            owner=owner
        )

        user_op = await cdp.evm.send_user_operation(
            smart_account=smart_account,
            network="base-sepolia",
            calls=[
                EncodedCall(
                    to="0x1234567890abcdef1234567890abcdef12345678",
                    value=0,
                    data="0x"
                )
            ]
        )

        print(f"User operation hash: {user_op.user_op_hash}")
        print(f"Status: {user_op.status}")

asyncio.run(send_single_call())
```

**`EncodedCall` fields:**

| Field | Type | Description |
|-------|------|-------------|
| `to` | `str` | Target contract or address |
| `value` | `int` | Amount of ETH to send (in wei). Use `0` for non-payable calls. |
| `data` | `str` | Hex-encoded calldata. Use `"0x"` for plain ETH transfers. |

### Encoding Contract Calls

For interacting with contracts, you need to ABI-encode the calldata. You can use `eth_abi` or `web3.py` for this:

```python
from eth_abi import encode

# Example: ERC-20 transfer(address to, uint256 amount)
# Function selector: first 4 bytes of keccak256("transfer(address,uint256)")
selector = "0xa9059cbb"
encoded_args = encode(
    ["address", "uint256"],
    ["0xRecipientAddress", 1000000]  # 1 USDC (6 decimals)
).hex()

calldata = selector + encoded_args

user_op = await cdp.evm.send_user_operation(
    smart_account=smart_account,
    network="base-sepolia",
    calls=[
        EncodedCall(
            to="0xUSDC_CONTRACT_ADDRESS",
            value=0,
            data=calldata
        )
    ]
)
```

---

## Batching Multiple Calls

One of the most powerful features of smart accounts is atomic batching. Multiple calls execute in a single user operation -- either all succeed or all revert.

```python
import asyncio
from cdp import CdpClient
from cdp.evm_call_types import EncodedCall

async def batch_operations():
    async with CdpClient() as cdp:
        owner = await cdp.evm.get_or_create_account(name="owner")
        smart_account = await cdp.evm.get_or_create_smart_account(
            name="batch-account",
            owner=owner
        )

        # Approve a token AND perform a swap in a single user operation
        approve_call = EncodedCall(
            to="0x4200000000000000000000000000000000000006",  # WETH
            value=0,
            data="0x095ea7b3..."  # approve(spender, amount)
        )

        swap_call = EncodedCall(
            to="0xDEXRouterAddress",
            value=0,
            data="0x38ed1739..."  # swapExactTokensForTokens(...)
        )

        send_eth_call = EncodedCall(
            to="0xRecipientAddress",
            value=10000000000000000,  # 0.01 ETH
            data="0x"
        )

        user_op = await cdp.evm.send_user_operation(
            smart_account=smart_account,
            network="base-sepolia",
            calls=[approve_call, swap_call, send_eth_call]
        )

        print(f"Batched user operation: {user_op.user_op_hash}")

asyncio.run(batch_operations())
```

**Why batching matters:**

- **Atomicity**: If the swap fails, the approval is also reverted. No dangling approvals.
- **Gas efficiency**: A single user operation with 3 calls costs less gas than 3 separate transactions.
- **UX simplicity**: The user signs once for the entire batch.
- **MEV protection**: All calls execute in the same transaction, reducing exposure to sandwich attacks.

### Practical Batching Patterns

| Pattern | Calls |
|---------|-------|
| Approve + Swap | `[approve, swap]` |
| Multi-send | `[transfer1, transfer2, transfer3]` |
| Approve + Deposit + Stake | `[approve, deposit, stake]` |
| Claim + Reinvest | `[claimRewards, approve, deposit]` |

---

## Paymaster Integration for Gasless Transactions

Paymasters are ERC-4337 contracts that pay gas on behalf of smart accounts. With a paymaster, users never need to hold ETH to interact with the chain.

### Sending a Gasless User Operation

```python
import asyncio
from cdp import CdpClient
from cdp.evm_call_types import EncodedCall

async def gasless_transaction():
    async with CdpClient() as cdp:
        owner = await cdp.evm.get_or_create_account(name="owner")
        smart_account = await cdp.evm.get_or_create_smart_account(
            name="gasless-account",
            owner=owner
        )

        user_op = await cdp.evm.send_user_operation(
            smart_account=smart_account,
            network="base-sepolia",
            calls=[
                EncodedCall(
                    to="0x1234567890abcdef1234567890abcdef12345678",
                    value=0,
                    data="0x"
                )
            ],
            paymaster_url="https://paymaster-url.com"
        )

        print(f"Gasless user operation: {user_op.user_op_hash}")

asyncio.run(gasless_transaction())
```

### How It Works

1. The SDK constructs the user operation and sends it to the paymaster URL
2. The paymaster evaluates the operation against its sponsorship policy (e.g., whitelisted contracts, spending limits, rate limits)
3. If approved, the paymaster returns a signature that authorizes gas sponsorship
4. The bundler includes the paymaster signature when submitting the user operation
5. On-chain, the EntryPoint deducts gas costs from the paymaster instead of the smart account

### Paymaster Considerations

- **The paymaster URL must implement the ERC-4337 paymaster API.** Coinbase Developer Platform offers a paymaster service for Base. Third-party services like Pimlico, Alchemy, and Stackup also provide paymaster endpoints.
- **Paymasters can reject operations.** If your operation does not match the paymaster's policy, the call will fail. Handle this gracefully.
- **Testnet paymasters are typically more permissive** than mainnet ones. Base Sepolia paymasters often sponsor any operation up to a gas limit.
- **Paymaster sponsorship is separate from the operation itself.** If the sponsored operation reverts on-chain, the paymaster still pays for the gas consumed.

```python
# Defensive paymaster usage
try:
    user_op = await cdp.evm.send_user_operation(
        smart_account=smart_account,
        network="base-sepolia",
        calls=[...],
        paymaster_url="https://paymaster-url.com"
    )
except Exception as e:
    if "paymaster" in str(e).lower():
        print("Paymaster rejected the operation. Falling back to self-pay.")
        user_op = await cdp.evm.send_user_operation(
            smart_account=smart_account,
            network="base-sepolia",
            calls=[...]
            # No paymaster_url -- smart account pays its own gas
        )
    else:
        raise
```

---

## Waiting for User Operation Confirmation

User operations are not immediately final. After submission, the bundler must include them in a block and the EntryPoint must execute them. Use `wait_for_user_operation` to block until the operation is confirmed on-chain.

```python
import asyncio
from cdp import CdpClient
from cdp.evm_call_types import EncodedCall

async def send_and_wait():
    async with CdpClient() as cdp:
        owner = await cdp.evm.get_or_create_account(name="owner")
        smart_account = await cdp.evm.get_or_create_smart_account(
            name="wait-account",
            owner=owner
        )

        # Send the operation
        user_op = await cdp.evm.send_user_operation(
            smart_account=smart_account,
            network="base-sepolia",
            calls=[
                EncodedCall(
                    to="0x1234567890abcdef1234567890abcdef12345678",
                    value=0,
                    data="0x"
                )
            ],
            paymaster_url="https://paymaster-url.com"
        )
        print(f"Submitted: {user_op.user_op_hash}")

        # Wait for on-chain confirmation
        receipt = await smart_account.wait_for_user_operation(
            user_op_hash=user_op.user_op_hash
        )

        print(f"Confirmed in block: {receipt.block_number}")
        print(f"Transaction hash: {receipt.transaction_hash}")
        print(f"Success: {receipt.success}")

asyncio.run(send_and_wait())
```

The `wait_for_user_operation` method polls until the operation is included in a block. The returned receipt contains:

| Field | Description |
|-------|-------------|
| `transaction_hash` | The on-chain transaction hash containing the user operation |
| `block_number` | Block in which the operation was confirmed |
| `success` | Whether the operation executed successfully |
| `gas_used` | Actual gas consumed |

### Timeout Handling

For production systems, wrap the wait in a timeout:

```python
import asyncio

try:
    receipt = await asyncio.wait_for(
        smart_account.wait_for_user_operation(user_op_hash=user_op.user_op_hash),
        timeout=120.0  # 2 minutes
    )
except asyncio.TimeoutError:
    print(f"Operation {user_op.user_op_hash} not confirmed within 120 seconds.")
    # The operation may still confirm later. Store the hash and check periodically.
```

---

## Full Example: Gasless Multi-Call with Confirmation

```python
import asyncio
from cdp import CdpClient
from cdp.evm_call_types import EncodedCall

USDC_BASE_SEPOLIA = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"

async def full_smart_account_flow():
    async with CdpClient() as cdp:
        # Setup
        owner = await cdp.evm.get_or_create_account(name="demo-owner")
        smart_account = await cdp.evm.get_or_create_smart_account(
            name="demo-smart-account",
            owner=owner
        )
        print(f"Owner:         {owner.address}")
        print(f"Smart Account: {smart_account.address}")

        # Build a batch of calls
        calls = [
            # Call 1: Transfer 0.001 ETH to address A
            EncodedCall(
                to="0xAAAA000000000000000000000000000000000001",
                value=1000000000000000,  # 0.001 ETH
                data="0x"
            ),
            # Call 2: Transfer 0.002 ETH to address B
            EncodedCall(
                to="0xBBBB000000000000000000000000000000000002",
                value=2000000000000000,  # 0.002 ETH
                data="0x"
            ),
        ]

        # Send with paymaster sponsorship
        user_op = await cdp.evm.send_user_operation(
            smart_account=smart_account,
            network="base-sepolia",
            calls=calls,
            paymaster_url="https://paymaster-url.com"
        )
        print(f"\nUser operation submitted: {user_op.user_op_hash}")

        # Wait for confirmation
        receipt = await smart_account.wait_for_user_operation(
            user_op_hash=user_op.user_op_hash
        )
        print(f"Confirmed in block {receipt.block_number}")
        print(f"Transaction: {receipt.transaction_hash}")
        print(f"Success: {receipt.success}")
        print(f"Gas used: {receipt.gas_used}")

asyncio.run(full_smart_account_flow())
```

---

## Exercises

| # | Exercise | File (Python) | File (TypeScript) |
|---|----------|---------------|-------------------|
| 1 | Create Smart Account | `exercises/python/05-smart-accounts/ex01_create_smart_account.py` | `exercises/typescript/05-smart-accounts/ex01-create-smart-account.ts` |
| 2 | User Operations | `exercises/python/05-smart-accounts/ex02_user_operations.py` | `exercises/typescript/05-smart-accounts/ex02-user-operations.ts` |
| 3 | Batch Calls | `exercises/python/05-smart-accounts/ex03_batch_calls.py` | `exercises/typescript/05-smart-accounts/ex03-batch-calls.ts` |

## Summary

| Operation | Method | Key Parameter |
|-----------|--------|---------------|
| Create EOA owner | `cdp.evm.create_account()` | -- |
| Create smart account | `cdp.evm.create_smart_account(owner=...)` | `owner` (EOA) |
| Idempotent creation | `cdp.evm.get_or_create_smart_account(name=..., owner=...)` | `name` |
| Send user operation | `cdp.evm.send_user_operation(...)` | `calls` (list of `EncodedCall`) |
| Gasless operation | `cdp.evm.send_user_operation(..., paymaster_url=...)` | `paymaster_url` |
| Wait for confirmation | `smart_account.wait_for_user_operation(user_op_hash=...)` | `user_op_hash` |

## Next Steps

Proceed to [Lesson 06: Staking](../06-staking/README.md) to learn how to stake ETH and SOL through the CDP Staking API.
