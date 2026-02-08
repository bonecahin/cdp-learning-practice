# Module 12: Capstone Project

## Overview

This is the final module. You will design, build, and document a complete application that uses the CDP SDK and demonstrates mastery of at least three modules from this course. There is no single "right" project --- you choose the problem, the architecture, and the scope. The goal is to combine multiple CDP capabilities into a cohesive, working application.

**Prerequisites:** All previous modules (or at minimum, Modules 00--03 plus three additional modules of your choice)
**Estimated time:** 60 minutes (or longer, depending on scope)

---

## Project Requirements

Your capstone project must meet these baseline requirements:

### Minimum Scope

1. **Combine at least 3 modules** from the course. For example: accounts + transfers + webhooks, or AgentKit + swaps + data API.
2. **Production-quality error handling.** All external calls (CDP API, network requests) must have proper error handling with retry logic where appropriate.
3. **Async-first design.** Use `async`/`await` throughout. No blocking calls in async contexts.
4. **Configuration via environment variables.** No hardcoded API keys, addresses, or secrets.
5. **At least one automated test** that validates core functionality.

### Deliverables

| Deliverable | Description |
|-------------|-------------|
| `main.py` | Entry point that runs the application |
| `README.md` | Documentation covering setup, architecture, and usage |
| `test_capstone.py` | At least one test validating core functionality |
| `.env.example` | Template showing required environment variables |

---

## Suggested Projects

Below are four project ideas at varying levels of ambition. You are free to modify these or propose something entirely different.

---

### Project 1: AI Treasury Agent

**Modules used:** AgentKit (07--09) + Token Operations (04) + Data API and Webhooks (11)

Build an AI agent that manages a treasury wallet. The agent monitors token balances, executes swaps when rebalancing thresholds are hit, and reports activity via webhook notifications.

#### Architecture

```
┌─────────────────────────────────────────────────────┐
│                   AI Treasury Agent                  │
│                                                      │
│  ┌──────────────┐  ┌──────────────┐  ┌────────────┐ │
│  │  Balance      │  │  Rebalance   │  │  Webhook   │ │
│  │  Monitor      │  │  Engine      │  │  Reporter  │ │
│  │              │  │              │  │            │ │
│  │  - Poll Data  │  │  - Check     │  │  - Listen  │ │
│  │    API every  │  │    thresholds│  │    for txs │ │
│  │    N seconds  │  │  - Execute   │  │  - Format  │ │
│  │  - Cache      │  │    swaps     │  │    reports │ │
│  │    balances   │  │  - Log       │  │  - Alert   │ │
│  └──────┬───────┘  └──────┬───────┘  └──────┬─────┘ │
│         │                 │                  │        │
│         └────────┬────────┘──────────────────┘        │
│                  │                                    │
│         ┌────────▼────────┐                           │
│         │  AgentKit Core   │                          │
│         │  (LLM + Actions) │                          │
│         └────────┬────────┘                           │
│                  │                                    │
└──────────────────┼────────────────────────────────────┘
                   │
          ┌────────▼────────┐
          │  CDP API / Base  │
          │  (Sepolia)       │
          └─────────────────┘
```

#### Key Components

```python
"""
AI Treasury Agent - Core Architecture

The agent uses AgentKit with custom action providers to:
1. Monitor balances via Data API
2. Rebalance by executing swaps
3. Report via formatted output (or webhook)
"""

import asyncio
from decimal import Decimal
from dataclasses import dataclass

from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpEvmWalletProvider,
    CdpEvmWalletProviderConfig,
    cdp_api_action_provider,
)
from cdp import CdpClient


@dataclass
class AllocationTarget:
    """Target allocation for a token in the portfolio."""
    token: str
    target_pct: Decimal   # Target percentage (e.g., 0.60 for 60%)
    tolerance: Decimal     # Allowed deviation before rebalance (e.g., 0.05 for 5%)


class TreasuryAgent:
    """
    AI-powered treasury manager.

    Monitors a wallet's token allocations and rebalances
    when positions drift beyond configured tolerances.
    """

    def __init__(self, targets: list[AllocationTarget], network: str = "base-sepolia"):
        self.targets = {t.token: t for t in targets}
        self.network = network

    async def get_portfolio(self, address: str) -> dict[str, Decimal]:
        """Query current token balances and compute allocation percentages."""
        async with CdpClient() as cdp:
            account = await cdp.evm.get_or_create_account(name=f"tracked-{address[:10]}")
            balances = await account.list_token_balances(network=self.network)

            holdings = {}
            for balance in balances:
                holdings[balance.token.symbol] = Decimal(balance.amount)

            return holdings

    def compute_rebalance_actions(
        self, holdings: dict[str, Decimal]
    ) -> list[dict]:
        """
        Compare current holdings against targets.
        Returns a list of swap actions needed to rebalance.
        """
        # Compute total portfolio value (simplified: assumes USD-denominated)
        total_value = sum(holdings.values())
        if total_value == 0:
            return []

        actions = []
        for token, target in self.targets.items():
            current_amount = holdings.get(token, Decimal("0"))
            current_pct = current_amount / total_value if total_value else Decimal("0")
            drift = abs(current_pct - target.target_pct)

            if drift > target.tolerance:
                target_amount = total_value * target.target_pct
                delta = target_amount - current_amount
                action = "buy" if delta > 0 else "sell"
                actions.append({
                    "token": token,
                    "action": action,
                    "amount": abs(delta),
                    "current_pct": float(current_pct),
                    "target_pct": float(target.target_pct),
                    "drift": float(drift),
                })

        return actions

    async def run_cycle(self, address: str):
        """Run one monitoring and rebalancing cycle."""
        holdings = await self.get_portfolio(address)
        actions = self.compute_rebalance_actions(holdings)

        if not actions:
            print("Portfolio is balanced. No action needed.")
            return

        for action in actions:
            print(
                f"REBALANCE: {action['action'].upper()} {action['amount']:.4f} "
                f"{action['token']} (drift: {action['drift']:.2%})"
            )
            # In a full implementation, execute swaps here using cdp.evm.swap()

        return actions
```

#### Evaluation Focus

- Does the agent correctly identify when rebalancing is needed?
- Are swap operations executed safely with proper error handling?
- Is the monitoring loop resilient to API failures?
- Are portfolio thresholds configurable?

---

### Project 2: Token Portfolio Tracker

**Modules used:** Accounts and Wallets (02) + Data API (11) + Transactions and Transfers (03)

Build a portfolio tracking system that monitors multiple wallets across networks, displays real-time allocation breakdowns, and triggers alerts when balances change.

#### Architecture

```
┌─────────────────────────────────────────────┐
│            Portfolio Tracker                  │
│                                              │
│  ┌─────────────┐     ┌──────────────────┐   │
│  │  Wallet      │     │  Alert Engine     │   │
│  │  Registry    │     │                  │   │
│  │              │     │  - Threshold     │   │
│  │  - Add/remove│     │    alerts        │   │
│  │    wallets   │     │  - Change        │   │
│  │  - Per-wallet│     │    detection     │   │
│  │    metadata  │     │  - Notification  │   │
│  └──────┬──────┘     └────────┬─────────┘   │
│         │                     │              │
│  ┌──────▼─────────────────────▼──────────┐   │
│  │          Data Aggregation Layer        │   │
│  │                                        │   │
│  │  - Query balances (Data API)           │   │
│  │  - Compute portfolio allocation        │   │
│  │  - Track historical snapshots          │   │
│  └──────────────┬────────────────────────┘   │
│                 │                             │
└─────────────────┼─────────────────────────────┘
                  │
         ┌────────▼────────┐
         │  CDP Data API    │
         └─────────────────┘
```

#### Key Components

```python
"""
Token Portfolio Tracker - Core Architecture
"""

import asyncio
import json
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal

from cdp import CdpClient


@dataclass
class WalletEntry:
    address: str
    label: str
    network: str = "base-sepolia"


@dataclass
class PortfolioSnapshot:
    timestamp: datetime
    balances: dict[str, dict[str, Decimal]]  # {address: {token: amount}}
    total_by_token: dict[str, Decimal]        # {token: total_amount}


class PortfolioTracker:
    """Track token balances across multiple wallets."""

    def __init__(self):
        self.wallets: list[WalletEntry] = []
        self.snapshots: list[PortfolioSnapshot] = []
        self.alerts: list[dict] = []

    def add_wallet(self, address: str, label: str, network: str = "base-sepolia"):
        self.wallets.append(WalletEntry(address=address, label=label, network=network))

    async def take_snapshot(self) -> PortfolioSnapshot:
        """Query all wallets and create a portfolio snapshot."""
        async with CdpClient() as cdp:
            all_balances: dict[str, dict[str, Decimal]] = {}

            for wallet in self.wallets:
                account = await cdp.evm.get_or_create_account(name=wallet.label)
                balances = await account.list_token_balances(network=wallet.network)

                wallet_balances = {}
                for balance in balances:
                    wallet_balances[balance.token.symbol] = Decimal(balance.amount)

                all_balances[wallet.address] = wallet_balances

            # Aggregate by token
            total_by_token: dict[str, Decimal] = {}
            for wallet_balances in all_balances.values():
                for token, amount in wallet_balances.items():
                    total_by_token[token] = total_by_token.get(token, Decimal("0")) + amount

            snapshot = PortfolioSnapshot(
                timestamp=datetime.utcnow(),
                balances=all_balances,
                total_by_token=total_by_token,
            )
            self.snapshots.append(snapshot)
            return snapshot

    def display_allocation(self, snapshot: PortfolioSnapshot):
        """Print portfolio allocation breakdown."""
        total = sum(snapshot.total_by_token.values())
        if total == 0:
            print("Portfolio is empty.")
            return

        print(f"\nPortfolio Snapshot ({snapshot.timestamp.isoformat()})")
        print("=" * 50)
        for token, amount in sorted(
            snapshot.total_by_token.items(),
            key=lambda x: x[1],
            reverse=True,
        ):
            pct = (amount / total) * 100
            bar = "#" * int(pct / 2)
            print(f"  {token:>6}: {amount:>12.6f}  ({pct:5.1f}%)  {bar}")
        print("=" * 50)

    def detect_changes(self) -> list[dict]:
        """Compare last two snapshots and detect significant changes."""
        if len(self.snapshots) < 2:
            return []

        prev = self.snapshots[-2]
        curr = self.snapshots[-1]

        changes = []
        all_tokens = set(prev.total_by_token.keys()) | set(curr.total_by_token.keys())

        for token in all_tokens:
            old_val = prev.total_by_token.get(token, Decimal("0"))
            new_val = curr.total_by_token.get(token, Decimal("0"))
            delta = new_val - old_val

            if delta != 0:
                changes.append({
                    "token": token,
                    "previous": float(old_val),
                    "current": float(new_val),
                    "delta": float(delta),
                    "direction": "increase" if delta > 0 else "decrease",
                })

        return changes
```

#### Evaluation Focus

- Does the tracker correctly aggregate balances across multiple wallets?
- Is allocation calculation correct, including edge cases (empty wallets, zero totals)?
- Are snapshots stored for historical comparison?
- Does change detection work across consecutive snapshots?

---

### Project 3: Micropayments API

**Modules used:** Payments and Onramp (10) + Accounts and Wallets (02) + SDK Fundamentals (01)

Build an x402-powered API that serves premium data behind stablecoin micropayment walls, along with a client that automatically pays for access.

#### Architecture

```
┌──────────────────┐          ┌──────────────────────┐
│   x402 Client     │          │   x402 API Server     │
│                   │          │                       │
│  - Auto-pay agent │  HTTP    │  - Free endpoints     │
│  - Balance check  │ ───────> │  - Paid endpoints     │
│  - Usage tracking │          │  - x402 middleware     │
│                   │ <─────── │  - Revenue tracking    │
│                   │          │                       │
└───────┬──────────┘          └───────────┬───────────┘
        │                                 │
        │         ┌──────────────┐        │
        └────────>│  Base Network │<───────┘
                  │  (USDC)      │
                  └──────────────┘
```

#### Key Components

```python
"""
Micropayments API - Server Side

A FastAPI server with multiple pricing tiers for different data endpoints.
"""

import uvicorn
from fastapi import FastAPI
from x402.fastapi import paywall_middleware

app = FastAPI(title="Premium Data Micropayments API")

PAYMENT_ADDRESS = "0xYourServerAddress"

paywall_middleware(
    app,
    facilitator_url="https://x402.org/facilitator",
    network="eip155:8453",
    pay_to=PAYMENT_ADDRESS,
)


# --- Free tier ---

@app.get("/api/v1/status")
async def status():
    return {"status": "ok", "tier": "free"}


# --- $0.001 per request ---

@app.get(
    "/api/v1/prices",
    openapi_extra={"x-402-payment": {"amount": "1000", "asset": "USDC", "network": "eip155:8453"}},
)
async def price_feed():
    return {"ETH": 3245.67, "BTC": 97123.45, "tier": "basic"}


# --- $0.01 per request ---

@app.get(
    "/api/v1/analysis",
    openapi_extra={"x-402-payment": {"amount": "10000", "asset": "USDC", "network": "eip155:8453"}},
)
async def market_analysis(query: str = "overview"):
    return {"query": query, "analysis": "...", "tier": "premium"}


# --- $0.10 per request ---

@app.get(
    "/api/v1/report",
    openapi_extra={"x-402-payment": {"amount": "100000", "asset": "USDC", "network": "eip155:8453"}},
)
async def full_report():
    return {"report": "...", "pages": 42, "tier": "enterprise"}
```

```python
"""
Micropayments API - Client Side

Tracks spending and usage across multiple x402 API calls.
"""

from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class UsageRecord:
    endpoint: str
    cost_usdc: Decimal
    timestamp: str
    tx_hash: str


class PayingClient:
    """Client that tracks x402 spending and enforces budgets."""

    def __init__(self, budget_usdc: Decimal = Decimal("1.00")):
        self.budget = budget_usdc
        self.spent = Decimal("0")
        self.usage: list[UsageRecord] = []

    @property
    def remaining(self) -> Decimal:
        return self.budget - self.spent

    def can_afford(self, cost: Decimal) -> bool:
        return self.remaining >= cost

    def record_payment(self, endpoint: str, cost: Decimal, tx_hash: str):
        self.spent += cost
        self.usage.append(UsageRecord(
            endpoint=endpoint,
            cost_usdc=cost,
            timestamp="...",
            tx_hash=tx_hash,
        ))

    def usage_summary(self) -> dict:
        return {
            "total_spent": float(self.spent),
            "budget_remaining": float(self.remaining),
            "request_count": len(self.usage),
            "by_endpoint": self._group_by_endpoint(),
        }

    def _group_by_endpoint(self) -> dict[str, dict]:
        grouped: dict[str, dict] = {}
        for record in self.usage:
            if record.endpoint not in grouped:
                grouped[record.endpoint] = {"count": 0, "total_cost": 0.0}
            grouped[record.endpoint]["count"] += 1
            grouped[record.endpoint]["total_cost"] += float(record.cost_usdc)
        return grouped
```

#### Evaluation Focus

- Does the server correctly price multiple endpoints?
- Does the client enforce budget limits?
- Is usage tracking accurate?
- Are error cases handled (insufficient USDC, payment failures, server errors)?

---

### Project 4: DeFi Agent

**Modules used:** AgentKit (07--09) + Token Operations (04) + Staking (06)

Build an AI agent that can check token prices, execute swaps, and interact with DeFi protocols. The agent makes autonomous decisions based on natural language instructions.

#### Architecture

```
┌──────────────────────────────────────────────────┐
│                   DeFi Agent                      │
│                                                   │
│  ┌────────────────────────────────────────────┐  │
│  │            LLM (OpenAI / Claude)            │  │
│  │  "Swap 50% of my ETH for USDC if ETH is   │  │
│  │   above $3000"                              │  │
│  └───────────────────┬────────────────────────┘  │
│                      │                            │
│  ┌───────────────────▼────────────────────────┐  │
│  │           AgentKit Action Router            │  │
│  │                                             │  │
│  │  ┌─────────┐ ┌─────────┐ ┌──────────────┐  │  │
│  │  │ CDP API  │ │ Swap    │ │ Custom       │  │  │
│  │  │ Actions  │ │ Actions │ │ DeFi Actions │  │  │
│  │  │          │ │         │ │              │  │  │
│  │  │ balance  │ │ swap    │ │ check_price  │  │  │
│  │  │ transfer │ │ quote   │ │ stake        │  │  │
│  │  │ faucet   │ │         │ │ portfolio    │  │  │
│  │  └─────────┘ └─────────┘ └──────────────┘  │  │
│  └───────────────────┬────────────────────────┘  │
│                      │                            │
└──────────────────────┼────────────────────────────┘
                       │
              ┌────────▼────────┐
              │  CDP API / DEX   │
              │  (Base Sepolia)  │
              └─────────────────┘
```

#### Key Components

```python
"""
DeFi Agent - Custom Action Provider

Extends AgentKit with DeFi-specific actions for price checking,
conditional swaps, and portfolio analysis.
"""

from decimal import Decimal

from coinbase_agentkit import (
    ActionProvider,
    Action,
    WalletProvider,
)
from cdp import CdpClient
from pydantic import BaseModel, Field


# --- Action Schemas ---

class CheckPriceInput(BaseModel):
    """Input for checking a token price."""
    from_token: str = Field(description="Token to price (e.g., 'ETH')")
    to_token: str = Field(default="USDC", description="Quote currency (e.g., 'USDC')")
    amount: str = Field(default="1", description="Amount of from_token to price")


class ConditionalSwapInput(BaseModel):
    """Input for a conditional swap."""
    from_token: str = Field(description="Token to sell")
    to_token: str = Field(description="Token to buy")
    amount: str = Field(description="Amount to swap")
    min_price: str = Field(description="Minimum acceptable price for from_token in to_token terms")


class PortfolioInput(BaseModel):
    """Input for portfolio analysis."""
    network: str = Field(default="base-sepolia", description="Network to query")


# --- Action Provider ---

class DeFiActionProvider(ActionProvider):
    """Custom action provider for DeFi operations."""

    def __init__(self):
        super().__init__("defi", "DeFi trading and analysis actions")

    def get_actions(self, wallet_provider: WalletProvider) -> list[Action]:
        return [
            Action(
                name="check_price",
                description="Check the current price of a token pair via swap quote",
                schema=CheckPriceInput,
                invoke=self._check_price,
                wallet_provider=wallet_provider,
            ),
            Action(
                name="conditional_swap",
                description="Execute a swap only if the price meets a minimum threshold",
                schema=ConditionalSwapInput,
                invoke=self._conditional_swap,
                wallet_provider=wallet_provider,
            ),
            Action(
                name="portfolio_summary",
                description="Get a summary of the wallet's token holdings",
                schema=PortfolioInput,
                invoke=self._portfolio_summary,
                wallet_provider=wallet_provider,
            ),
        ]

    async def _check_price(
        self, wallet_provider: WalletProvider, args: dict
    ) -> str:
        """Check token price using a swap quote."""
        params = CheckPriceInput(**args)

        async with CdpClient() as cdp:
            quote = await cdp.evm.get_swap_quote(
                address=wallet_provider.get_address(),
                from_token=params.from_token.lower(),
                to_token=params.to_token.lower(),
                amount=params.amount,
                network="base-sepolia",
            )

            price = Decimal(quote.to_amount) / Decimal(params.amount)
            return (
                f"Price: {params.amount} {params.from_token} = "
                f"{quote.to_amount} {params.to_token} "
                f"(rate: {price:.4f} {params.to_token}/{params.from_token})"
            )

    async def _conditional_swap(
        self, wallet_provider: WalletProvider, args: dict
    ) -> str:
        """Execute a swap only if price conditions are met."""
        params = ConditionalSwapInput(**args)

        async with CdpClient() as cdp:
            # Get quote first
            quote = await cdp.evm.get_swap_quote(
                address=wallet_provider.get_address(),
                from_token=params.from_token.lower(),
                to_token=params.to_token.lower(),
                amount=params.amount,
                network="base-sepolia",
            )

            effective_price = Decimal(quote.to_amount) / Decimal(params.amount)
            min_price = Decimal(params.min_price)

            if effective_price < min_price:
                return (
                    f"Swap skipped: current price {effective_price:.4f} "
                    f"is below minimum {min_price:.4f}"
                )

            # Price is acceptable --- execute the swap
            result = await cdp.evm.swap(
                address=wallet_provider.get_address(),
                from_token=params.from_token.lower(),
                to_token=params.to_token.lower(),
                amount=params.amount,
                network="base-sepolia",
            )

            return (
                f"Swap executed: {params.amount} {params.from_token} -> "
                f"{quote.to_amount} {params.to_token} "
                f"(tx: {result.transaction_hash})"
            )

    async def _portfolio_summary(
        self, wallet_provider: WalletProvider, args: dict
    ) -> str:
        """Get wallet portfolio summary."""
        params = PortfolioInput(**args)

        async with CdpClient() as cdp:
            account = await cdp.evm.get_or_create_account(
                address=wallet_provider.get_address()
            )
            balances = await account.list_token_balances(network=params.network)

            if not balances:
                return "Wallet has no token balances on this network."

            lines = [f"Portfolio on {params.network}:"]
            for balance in balances:
                lines.append(f"  {balance.token.symbol}: {balance.amount}")

            return "\n".join(lines)


def defi_action_provider() -> DeFiActionProvider:
    """Factory function for the DeFi action provider."""
    return DeFiActionProvider()
```

#### Evaluation Focus

- Does the agent correctly parse natural language instructions into swap parameters?
- Does the conditional swap correctly check price thresholds before executing?
- Is the portfolio summary accurate?
- Are all external calls wrapped in proper error handling?

---

## Starter Code

A starter template is provided at `exercises/python/12-capstone-project/starter.py`. It includes:

- Project skeleton with the required file structure
- Environment variable loading
- CDP client initialization
- Placeholder classes and functions with `TODO` markers
- A basic test template

```python
"""
CDP Capstone Project - Starter Template

Choose one of the suggested projects (or create your own) and
implement it using this skeleton as a starting point.

Requirements:
    - Combine at least 3 modules from the course
    - Production-quality error handling
    - Async-first design
    - Configuration via environment variables
    - At least one automated test
"""

import asyncio
import os
import logging
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ──────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────

NETWORK = os.environ.get("CDP_NETWORK_ID", "base-sepolia")


# ──────────────────────────────────────────────
# Core Application
# ──────────────────────────────────────────────

class CapstoneApp:
    """
    Your capstone application.

    TODO: Rename this class to something descriptive.
    TODO: Add initialization parameters.
    TODO: Implement core methods.
    """

    def __init__(self, network: str = NETWORK):
        self.network = network

    async def setup(self):
        """Initialize resources (CDP client, accounts, etc.)."""
        # TODO: Initialize your application
        pass

    async def run(self):
        """Main application loop or workflow."""
        # TODO: Implement your main logic
        pass

    async def teardown(self):
        """Clean up resources."""
        # TODO: Clean up
        pass


# ──────────────────────────────────────────────
# Entry Point
# ──────────────────────────────────────────────

async def main():
    app = CapstoneApp()

    try:
        await app.setup()
        await app.run()
    except KeyboardInterrupt:
        logger.info("Shutting down...")
    except Exception as e:
        logger.error(f"Application error: {e}")
        raise
    finally:
        await app.teardown()


if __name__ == "__main__":
    asyncio.run(main())
```

---

## Architecture Guidelines

Regardless of which project you choose, follow these structural patterns:

### Separation of Concerns

```
your_project/
├── main.py              # Entry point --- thin, just wires things together
├── config.py            # All configuration and environment variables
├── core/
│   ├── __init__.py
│   ├── portfolio.py     # Business logic (no CDP imports)
│   └── alerts.py        # Alert/notification logic
├── cdp_adapters/
│   ├── __init__.py
│   ├── balances.py      # CDP Data API wrapper
│   ├── swaps.py         # CDP Swap wrapper
│   └── webhooks.py      # CDP Webhook wrapper
├── tests/
│   ├── test_portfolio.py
│   └── test_alerts.py
├── README.md
└── .env.example
```

Isolate CDP SDK calls in adapter modules. Your core business logic should be testable without hitting the CDP API.

### Error Handling Pattern

```python
import asyncio
import logging
from cdp import CdpClient

logger = logging.getLogger(__name__)

MAX_RETRIES = 3
RETRY_DELAY = 2.0


async def resilient_balance_check(address: str, network: str) -> dict:
    """
    Query balances with retry logic and structured error handling.
    """
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            async with CdpClient() as cdp:
                account = await cdp.evm.get_or_create_account(name=f"tracked-{address[:10]}")
                balances = await account.list_token_balances(network=network)
                return {b.token.symbol: b.amount for b in balances}

        except Exception as e:
            logger.warning(
                f"Balance check failed (attempt {attempt}/{MAX_RETRIES}): {e}"
            )
            if attempt < MAX_RETRIES:
                await asyncio.sleep(RETRY_DELAY * attempt)
            else:
                logger.error(f"Balance check exhausted all retries for {address}")
                raise
```

### Testing Strategy

Your capstone must include at least one test. Here is the recommended approach:

```python
"""
test_capstone.py - Capstone project tests

Test your business logic without hitting the CDP API where possible.
Use real API calls sparingly and mark them appropriately.
"""

import pytest
from decimal import Decimal

# Import your core business logic (not CDP adapters)
# from core.portfolio import compute_allocation, detect_drift


class TestPortfolioLogic:
    """Test pure business logic without API calls."""

    def test_allocation_calculation(self):
        holdings = {"ETH": Decimal("1.0"), "USDC": Decimal("3000.0")}
        # allocation = compute_allocation(holdings)
        # assert allocation["ETH"] == pytest.approx(0.5, abs=0.01)
        pass  # TODO: implement

    def test_empty_portfolio(self):
        holdings = {}
        # allocation = compute_allocation(holdings)
        # assert allocation == {}
        pass  # TODO: implement

    def test_drift_detection(self):
        targets = {"ETH": Decimal("0.5"), "USDC": Decimal("0.5")}
        current = {"ETH": Decimal("0.7"), "USDC": Decimal("0.3")}
        # actions = detect_drift(current, targets, tolerance=Decimal("0.05"))
        # assert len(actions) == 2
        pass  # TODO: implement


@pytest.mark.asyncio
@pytest.mark.slow
class TestCDPIntegration:
    """Integration tests that hit the real CDP API. Run sparingly."""

    async def test_balance_query(self):
        """Verify we can query balances on testnet."""
        # async with CdpClient() as cdp:
        #     account = await cdp.evm.create_account()
        #     balances = await account.list_token_balances(network="base-sepolia")
        #     assert isinstance(balances, list)
        pass  # TODO: implement
```

Run tests:

```bash
# Run fast unit tests only
pytest tests/ -v -m "not slow"

# Run all tests including integration
pytest tests/ -v
```

---

## Evaluation Criteria

Your capstone will be evaluated on the following dimensions:

| Criterion | Weight | What We Look For |
|-----------|--------|------------------|
| **Functionality** | 30% | Does it work? Does it combine 3+ modules correctly? |
| **Error Handling** | 20% | Retry logic, graceful failures, informative error messages |
| **Code Quality** | 20% | Clean structure, type hints, meaningful names, DRY |
| **Documentation** | 15% | Clear README, inline comments on non-obvious logic, docstrings |
| **Testing** | 15% | At least one test, separation of unit and integration tests |

### Common Pitfalls to Avoid

- **Hardcoded values.** Addresses, amounts, network IDs, and API keys must come from configuration.
- **Bare `except` clauses.** Always catch specific exceptions. Log the error. Decide whether to retry or propagate.
- **Synchronous blocking.** All I/O must be `async`. Do not use `requests` --- use `httpx` with `async`.
- **Missing cleanup.** If you open resources (clients, connections, files), close them. Use `async with` context managers.
- **No tests.** Even one meaningful test demonstrates engineering discipline.

---

## How to Present Your Project

When you are done, your project should be self-contained and runnable by someone who has never seen it before. Include the following in your `README.md`:

1. **What it does** --- one paragraph describing the application.
2. **Which modules it uses** --- list the 3+ CDP modules and how each is used.
3. **Setup instructions** --- how to install dependencies and configure environment variables.
4. **How to run it** --- the exact command(s) to start the application.
5. **How to test it** --- the exact command(s) to run tests.
6. **Architecture** --- a brief description or diagram of the system structure.
7. **Tradeoffs and limitations** --- what you would improve with more time.

---

## Exercises

This module has one exercise in `exercises/python/12-capstone-project/`:

| Exercise | File | Objective |
|----------|------|-----------|
| 1 | `starter.py` | Build a complete CDP-powered application |

The capstone exercise is open-ended. There is no single correct solution. Run your own tests:

```bash
pytest tests/python/test_12_capstone.py -v
```

---

## Further Reading

- [CDP Documentation](https://docs.cdp.coinbase.com/)
- [AgentKit Architecture](https://docs.cdp.coinbase.com/agent-kit/core-concepts/architecture-explained)
- [Base Sepolia Explorer](https://sepolia.basescan.org/)
- [Python asyncio Best Practices](https://docs.python.org/3/library/asyncio.html)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

---

## Congratulations

If you have reached this point, you have worked through the entire CDP learning platform. You know how to create and manage blockchain accounts, send transactions and tokens, execute swaps, build AI agents with onchain capabilities, set up stablecoin payment APIs, query blockchain data, and process real-time events.

The CDP SDK is actively developed. New features, networks, and action providers are added regularly. Keep an eye on the [CDP changelog](https://docs.cdp.coinbase.com/) and the [AgentKit GitHub repository](https://github.com/coinbase/agentkit) for updates.

Build something great.
