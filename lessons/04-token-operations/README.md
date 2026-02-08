# Module 04: Token Operations

## Prerequisites

- Completed Lessons 01-03 (SDK setup, accounts, transactions)
- A funded account on Base Sepolia (testnet) or Base (mainnet)
- Familiarity with ERC-20 token standards and wei-based amounts

---

## Checking Token Balances

Before performing any token operation, you need visibility into what an account holds. The SDK exposes this through `list_token_balances`, which returns native and ERC-20 balances for a given network.

```python
import asyncio
from cdp import CdpClient

async def check_balances():
    async with CdpClient() as cdp:
        account = await cdp.evm.create_account()

        balances = await account.list_token_balances(network="base-sepolia")

        for balance in balances:
            print(f"Token: {balance.token.symbol}")
            print(f"  Contract: {balance.token.contract_address}")
            print(f"  Amount:   {balance.amount}")
            print(f"  Decimals: {balance.token.decimals}")

asyncio.run(check_balances())
```

Key details:

- The `network` parameter is required. Common values: `"base-sepolia"` (testnet), `"base"` (mainnet), `"ethereum-mainnet"`.
- Results include both the native token (ETH) and any ERC-20 tokens the account holds.
- Amounts are returned as raw integer strings (wei for ETH, smallest unit for ERC-20s). You must divide by `10 ** decimals` to get the human-readable value.

### Converting Raw Amounts

```python
from decimal import Decimal

def to_human_readable(raw_amount: str, decimals: int) -> Decimal:
    """Convert a raw token amount to its human-readable decimal form."""
    return Decimal(raw_amount) / Decimal(10 ** decimals)

# Example: 1000000 with 6 decimals (USDC) -> 1.000000
print(to_human_readable("1000000", 6))  # Decimal('1.000000')

# Example: 1000000000000000000 with 18 decimals (ETH/WETH) -> 1.0
print(to_human_readable("1000000000000000000", 18))  # Decimal('1.000000000000000000')
```

---

## Token Swaps

The CDP SDK supports on-chain token swaps through multiple patterns, each offering a different level of control. All swap functionality routes through on-chain DEX liquidity (primarily Uniswap on Base).

### Common Token Addresses (Base Mainnet)

| Token | Address |
|-------|---------|
| WETH  | `0x4200000000000000000000000000000000000006` |
| USDC  | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |
| DAI   | `0x50c5725949A6F0c72E6C4a641F24049A917DB0Cb` |
| cbETH | `0x2Ae3F1Ec7F1F5012CFEab0185bfc7aa3cf0DEc22` |

Use `"eth"` as the token identifier when swapping native ETH (not WETH).

---

### Pattern 1: All-in-One Swap (Recommended)

This is the simplest path. A single call handles quoting, approval (if needed), and execution. Use this when you want to swap and do not need to inspect the quote beforehand.

```python
import asyncio
from cdp import CdpClient
from cdp.actions.evm.swap import AccountSwapOptions

async def swap_weth_to_usdc():
    async with CdpClient() as cdp:
        account = await cdp.evm.get_or_create_account(name="swap-account")

        result = await account.swap(AccountSwapOptions(
            network="base",
            from_token="0x4200000000000000000000000000000000000006",  # WETH
            to_token="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",    # USDC
            from_amount="1000000000000000000",  # 1 WETH (18 decimals)
            slippage_bps=100  # 1% slippage tolerance
        ))

        print(f"Swap transaction hash: {result.transaction_hash}")
        print(f"Status: {result.status}")

asyncio.run(swap_weth_to_usdc())
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `network` | `str` | Target network (e.g., `"base"`, `"base-sepolia"`) |
| `from_token` | `str` | Contract address of the source token, or `"eth"` for native ETH |
| `to_token` | `str` | Contract address of the destination token, or `"eth"` for native ETH |
| `from_amount` | `str` | Amount to swap in the source token's smallest unit (wei) |
| `slippage_bps` | `int` | Maximum acceptable slippage in basis points (100 = 1%) |

---

### Pattern 2: Price-Only Query

When you need to show the user an estimated exchange rate without committing to a swap, use the price query. This does not create a transaction or require any token approvals.

```python
import asyncio
from cdp import CdpClient

async def check_swap_price():
    async with CdpClient() as cdp:
        account = await cdp.evm.get_or_create_account(name="price-check-account")

        price = await cdp.evm.get_swap_price(
            from_token="0x4200000000000000000000000000000000000006",  # WETH
            to_token="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",    # USDC
            from_amount="1000000000000000000",  # 1 WETH
            network="base",
            taker=account.address
        )

        print(f"Estimated output: {price.to_amount}")
        print(f"Price impact: {price.price_impact}")
        print(f"Liquidity available: {price.liquidity_available}")

asyncio.run(check_swap_price())
```

This is useful for:

- Building UIs that display exchange rates before the user confirms
- Checking liquidity availability before attempting a swap
- Comparing rates across different token pairs programmatically

The `taker` parameter is the address of the account that would execute the swap. It is required because pricing can vary based on the taker's existing approvals and token balances.

---

### Pattern 3: Quote-Then-Execute

This pattern separates the quoting step from execution, giving you a window to inspect the quote (output amount, price impact, gas estimate) and decide whether to proceed.

```python
import asyncio
from cdp import CdpClient

async def quote_then_execute():
    async with CdpClient() as cdp:
        account = await cdp.evm.get_or_create_account(name="quote-account")

        # Step 1: Get a quote
        swap_quote = await account.quote_swap(
            from_token="0x4200000000000000000000000000000000000006",  # WETH
            to_token="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",    # USDC
            from_amount="1000000000000000000",  # 1 WETH
            network="base",
            slippage_bps=100
        )

        # Step 2: Inspect the quote
        print(f"Expected output: {swap_quote.to_amount}")
        print(f"Liquidity available: {swap_quote.liquidity_available}")
        print(f"Price impact: {swap_quote.price_impact}")

        # Step 3: Execute only if conditions are met
        if swap_quote.liquidity_available:
            result = await swap_quote.execute()
            print(f"Swap executed: {result.transaction_hash}")
        else:
            print("Insufficient liquidity, aborting swap.")

asyncio.run(quote_then_execute())
```

Quotes have a limited validity window. The underlying DEX pricing can shift between the time you fetch the quote and when you execute. If the price moves beyond your `slippage_bps` tolerance, the transaction will revert on-chain.

**When to use quote-then-execute over all-in-one:**

- You need to display the exact output amount to a user for confirmation
- Your application logic requires conditional execution based on price impact thresholds
- You want to log or audit quotes before execution

---

## Smart Account Swaps with Gas Sponsorship

If you are working with smart accounts (see Lesson 05), swaps can be sponsored via a paymaster so the user pays zero gas. Use `SmartAccountSwapOptions` instead of `AccountSwapOptions`.

```python
import asyncio
from cdp import CdpClient
from cdp.actions.evm.swap import SmartAccountSwapOptions

async def gasless_swap():
    async with CdpClient() as cdp:
        owner = await cdp.evm.create_account()
        smart_account = await cdp.evm.create_smart_account(owner=owner)

        result = await smart_account.swap(SmartAccountSwapOptions(
            network="base",
            from_token="0x4200000000000000000000000000000000000006",  # WETH
            to_token="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",    # USDC
            from_amount="1000000000000000000",  # 1 WETH
            slippage_bps=100,
            paymaster_url="https://paymaster.example.com"
        ))

        print(f"User operation hash: {result.user_op_hash}")
        print(f"Status: {result.status}")

asyncio.run(gasless_swap())
```

The `paymaster_url` points to an ERC-4337 paymaster service that agrees to cover gas costs on behalf of the smart account. When a paymaster is specified:

1. The swap is bundled as a user operation (not a standard transaction)
2. The paymaster service is called to sign the gas sponsorship
3. The bundler submits the user operation on-chain
4. The smart account's owner pays nothing in gas

Without a `paymaster_url`, the smart account itself must hold ETH to cover gas.

---

## Understanding Slippage, Liquidity, and Gas

### Slippage

Slippage is the difference between the expected output of a swap and the actual output at execution time. It occurs because on-chain prices are determined by pool reserves, which change with every trade.

The `slippage_bps` parameter sets your maximum tolerance:

| Value | Meaning |
|-------|---------|
| `50`  | 0.5% maximum slippage |
| `100` | 1% maximum slippage |
| `300` | 3% maximum slippage |
| `1000` | 10% maximum slippage |

If actual slippage exceeds your tolerance, the transaction reverts. You still pay gas for the failed transaction (unless using a paymaster).

**Guidelines:**

- Stablecoin-to-stablecoin swaps: 10-50 bps is usually sufficient
- Major pairs (ETH/USDC): 50-100 bps is reasonable
- Low-liquidity tokens: 300+ bps may be necessary
- Never set slippage to 0 in production -- transactions will almost always fail

### Liquidity

The `liquidity_available` field in price and quote responses indicates whether the DEX has enough reserves to fulfill your swap at the requested size. Always check this before executing.

```python
if not swap_quote.liquidity_available:
    # Consider: reducing the swap amount, trying a different pair,
    # or routing through an intermediate token
    raise ValueError("Insufficient liquidity for this swap")
```

Large swaps relative to pool depth will have higher price impact, meaning you receive fewer tokens per unit spent.

### Gas Costs

Swap transactions are more gas-intensive than simple transfers because they interact with DEX router contracts. Typical gas usage:

- Simple ETH transfer: ~21,000 gas
- ERC-20 transfer: ~65,000 gas
- Token swap (single hop): ~150,000-250,000 gas
- Token swap (multi-hop): ~300,000-500,000 gas

When using smart accounts with paymasters, gas is abstracted away entirely. For EOA swaps, ensure the account holds sufficient ETH to cover gas in addition to the swap amount.

---

## Putting It Together: Balance Check, Price Check, Swap

```python
import asyncio
from decimal import Decimal
from cdp import CdpClient
from cdp.actions.evm.swap import AccountSwapOptions

WETH = "0x4200000000000000000000000000000000000006"
USDC = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"

async def informed_swap():
    async with CdpClient() as cdp:
        account = await cdp.evm.get_or_create_account(name="trader")

        # 1. Check current balances
        balances = await account.list_token_balances(network="base")
        weth_balance = None
        for b in balances:
            if b.token.contract_address and b.token.contract_address.lower() == WETH.lower():
                weth_balance = b.amount
                print(f"WETH balance: {Decimal(b.amount) / Decimal(10**18)} WETH")
            if b.token.symbol == "ETH":
                print(f"ETH balance:  {Decimal(b.amount) / Decimal(10**18)} ETH")

        if not weth_balance or int(weth_balance) == 0:
            print("No WETH to swap.")
            return

        # 2. Check the price before committing
        price = await cdp.evm.get_swap_price(
            from_token=WETH,
            to_token=USDC,
            from_amount=weth_balance,
            network="base",
            taker=account.address
        )

        if not price.liquidity_available:
            print("Insufficient liquidity.")
            return

        expected_usdc = Decimal(price.to_amount) / Decimal(10**6)
        print(f"Expected output: {expected_usdc} USDC")

        # 3. Execute the swap
        result = await account.swap(AccountSwapOptions(
            network="base",
            from_token=WETH,
            to_token=USDC,
            from_amount=weth_balance,
            slippage_bps=100
        ))

        print(f"Swap complete: {result.transaction_hash}")

        # 4. Verify updated balances
        updated_balances = await account.list_token_balances(network="base")
        for b in updated_balances:
            print(f"  {b.token.symbol}: {b.amount}")

asyncio.run(informed_swap())
```

---

## Exercises

| # | Exercise | File (Python) | File (TypeScript) |
|---|----------|---------------|-------------------|
| 1 | Token Balances | `exercises/python/04-token-operations/ex01_token_balances.py` | `exercises/typescript/04-token-operations/ex01-token-balances.ts` |
| 2 | Token Swap | `exercises/python/04-token-operations/ex02_token_swap.py` | `exercises/typescript/04-token-operations/ex02-token-swap.ts` |
| 3 | Quote Then Execute | `exercises/python/04-token-operations/ex03_quote_then_execute.py` | `exercises/typescript/04-token-operations/ex03-quote-then-execute.ts` |
| 4 | Gas Sponsorship | `exercises/python/04-token-operations/ex04_gas_sponsorship.py` | `exercises/typescript/04-token-operations/ex04-gas-sponsorship.ts` |

## Summary

| Operation | Method | Returns |
|-----------|--------|---------|
| Check balances | `account.list_token_balances(network=...)` | List of token balances |
| All-in-one swap | `account.swap(AccountSwapOptions(...))` | Swap result with tx hash |
| Price query | `cdp.evm.get_swap_price(...)` | Price estimate (no execution) |
| Quote swap | `account.quote_swap(...)` | Quote object with `.execute()` |
| Execute quote | `swap_quote.execute()` | Swap result with tx hash |
| Smart account swap | `smart_account.swap(SmartAccountSwapOptions(...))` | Result with user op hash |

## Next Steps

Proceed to [Lesson 05: Smart Accounts](../05-smart-accounts/README.md) to learn about account abstraction, batched operations, and gasless transactions through paymasters.
