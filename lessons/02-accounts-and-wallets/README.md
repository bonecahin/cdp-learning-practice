# Module 02: Accounts & Wallets

## Objective

Create and manage EVM and Solana accounts. Understand server accounts, imported accounts, smart accounts, and the get-or-create pattern.

## Prerequisites

- [Module 01: SDK Fundamentals](../01-sdk-fundamentals/README.md) completed

## Concepts

### Account Types

1. **Server Accounts** — Keys generated and stored by CDP (default, recommended)
2. **Imported Accounts** — You provide an existing private key for CDP to manage
3. **Smart Accounts (EVM only)** — ERC-4337 account abstraction smart contracts

### Creating Accounts

**Python:**
```python
evm_account = await cdp.evm.create_account()
named = await cdp.evm.create_account(name="MyAccount")
account = await cdp.evm.get_or_create_account(name="Persistent")
sol_account = await cdp.solana.create_account()
```

**TypeScript:**
```typescript
const evmAccount = await cdp.evm.createAccount();
const named = await cdp.evm.createAccount({ name: "MyAccount" });
const account = await cdp.evm.getOrCreateAccount({ name: "Persistent" });
const solAccount = await cdp.solana.createAccount();
```

### Import & Export

```python
# Python
imported = await cdp.evm.import_account(private_key="0x...", name="Imported")
key = await cdp.evm.export_account(name="MyAccount")
```

```typescript
// TypeScript
const imported = await cdp.evm.importAccount({ privateKey: "0x...", name: "Imported" });
const key = await cdp.evm.exportAccount({ name: "MyAccount" });
```

### Faucet (Testnet Funds)

```python
await cdp.evm.request_faucet(address=account.address, network="base-sepolia", token="eth")
```

```typescript
await cdp.evm.requestFaucet({ address: account.address, network: "base-sepolia", token: "eth" });
```

## Exercises

| # | Exercise | Description |
|---|----------|-------------|
| 01 | Create EVM Account | Create an EVM account, verify address format |
| 02 | Create Solana Account | Create a Solana account, compare address formats |
| 03 | Import & Export | Import a private key, export and verify it matches |
| 04 | Account Policies | Create an account with a transaction policy |

## Next Module

[Module 03: Transactions & Transfers →](../03-transactions-and-transfers/README.md)
