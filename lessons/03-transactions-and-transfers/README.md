# Module 03: Transactions & Transfers

## Objective

Send ETH and ERC-20 transfers between accounts, construct low-level transactions, and monitor transaction status.

## Prerequisites

- [Module 02: Accounts & Wallets](../02-accounts-and-wallets/README.md) completed

## Concepts

### High-Level Transfers

**Python:**
```python
from cdp import parse_units

# ETH transfer
tx = await sender.transfer(to="0x...", amount=Web3.to_wei("0.001", "ether"), token="eth", network="base-sepolia")

# USDC transfer (6 decimals)
tx = await sender.transfer(to="0x...", amount=parse_units("1.00", 6), token="usdc", network="base-sepolia")

# Transfer to account object
tx = await sender.transfer(to=receiver, amount=parse_units("0.50", 6), token="usdc", network="base-sepolia")
```

**TypeScript:**
```typescript
import { parseEther, parseUnits } from "viem";

const { transactionHash } = await sender.transfer({ to: "0x...", amount: parseEther("0.001"), token: "eth", network: "base-sepolia" });
const { transactionHash } = await sender.transfer({ to: "0x...", amount: parseUnits("1.00", 6), token: "usdc", network: "base-sepolia" });
```

### Low-Level Transactions

**Python:**
```python
from cdp.evm_transaction_types import TransactionRequestEIP1559

tx_hash = await cdp.evm.send_transaction(
    address=account.address,
    transaction=TransactionRequestEIP1559(to="0x...", value=amount),
    network="base-sepolia",
)
```

**TypeScript:**
```typescript
const { transactionHash } = await cdp.evm.sendTransaction({
    address: account.address,
    network: "base-sepolia",
    transaction: { to: "0x...", value: parseEther("0.001") },
});
```

### Checking Balances

```python
balances = await account.list_token_balances(network="base-sepolia")
```
```typescript
const balances = await account.listTokenBalances({ network: "base-sepolia" });
```

## Exercises

| # | Exercise | Description |
|---|----------|-------------|
| 01 | Request Faucet | Fund an account with testnet ETH |
| 02 | Send ETH | Transfer ETH between two accounts |
| 03 | Send USDC | Transfer USDC tokens between accounts |
| 04 | Batch Transfers | Send multiple transfers and track hashes |

## Next Module

[Module 04: Token Operations →](../04-token-operations/README.md)
