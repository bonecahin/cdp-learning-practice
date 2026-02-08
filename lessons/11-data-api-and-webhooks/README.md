# Module 11: Data API and Webhooks

## Overview

Building onchain applications requires two data access patterns: **pull** (querying current state on demand) and **push** (receiving notifications when state changes). CDP provides both:

- **Data API** lets you query wallet balances and transaction history across networks. This is the pull model --- you ask for data when you need it.
- **Webhooks** deliver real-time notifications to your server when onchain events occur. This is the push model --- data comes to you as soon as something happens.

Together, these cover the full spectrum of data needs: checking balances before a transfer, displaying portfolio values, tracking transaction confirmations, and triggering business logic when specific onchain events fire.

**Prerequisites:** Module 01 (SDK Fundamentals)
**Estimated time:** 30 minutes

---

## Part 1: Data API --- Querying Onchain State

### Token Balances

The most common data query is "what tokens does this account hold?" The CDP SDK exposes this directly on account objects:

```python
import asyncio
from cdp import CdpClient


async def check_balances():
    async with CdpClient() as cdp:
        # Create or reference an account
        account = await cdp.evm.create_account()

        # Request testnet funds so we have something to query
        await cdp.evm.request_faucet(
            address=account.address,
            network="base-sepolia",
            token="eth",
        )

        # Query all token balances for this account
        balances = await account.list_token_balances(network="base-sepolia")

        for balance in balances:
            print(f"{balance.token.symbol}: {balance.amount}")


asyncio.run(check_balances())
```

The `list_token_balances` method returns all tokens the account holds on the specified network, including native tokens (ETH) and ERC-20 tokens (USDC, WETH, etc.). Each balance object contains:

| Field | Type | Description |
|-------|------|-------------|
| `balance.token.symbol` | `str` | Token ticker (e.g., `ETH`, `USDC`) |
| `balance.token.name` | `str` | Full token name (e.g., `Ether`, `USD Coin`) |
| `balance.token.decimals` | `int` | Token decimal places (e.g., `18` for ETH, `6` for USDC) |
| `balance.token.contract_address` | `str` | Token contract address (empty for native tokens) |
| `balance.amount` | `str` | Human-readable balance (e.g., `"0.1"`) |

### Querying Specific Token Balances

You can also query a specific token balance rather than listing all tokens:

```python
async def check_usdc_balance():
    async with CdpClient() as cdp:
        account = await cdp.evm.create_account()

        # Check ETH balance specifically
        balances = await account.list_token_balances(network="base-sepolia")

        eth_balance = None
        usdc_balance = None

        for balance in balances:
            if balance.token.symbol == "ETH":
                eth_balance = balance.amount
            elif balance.token.symbol == "USDC":
                usdc_balance = balance.amount

        print(f"ETH:  {eth_balance or '0'}")
        print(f"USDC: {usdc_balance or '0'}")
```

### Multi-Account Balance Aggregation

A common pattern is checking balances across multiple accounts to build a portfolio view:

```python
async def portfolio_summary(addresses: list[str], network: str = "base-sepolia"):
    """
    Aggregate token balances across multiple accounts.

    Returns a dict mapping token symbols to total balances.
    """
    async with CdpClient() as cdp:
        portfolio: dict[str, float] = {}

        for address in addresses:
            # Create an account reference for each address
            account = await cdp.evm.get_or_create_account(name=f"monitored-{address[:10]}")
            balances = await account.list_token_balances(network=network)

            for balance in balances:
                symbol = balance.token.symbol
                amount = float(balance.amount)
                portfolio[symbol] = portfolio.get(symbol, 0.0) + amount

        return portfolio


async def main():
    addresses = [
        "0x1111111111111111111111111111111111111111",
        "0x2222222222222222222222222222222222222222",
    ]

    portfolio = await portfolio_summary(addresses)

    print("Portfolio Summary:")
    print("-" * 30)
    for symbol, amount in sorted(portfolio.items()):
        print(f"  {symbol:>6}: {amount:.6f}")


asyncio.run(main())
```

### Transaction History via REST API

The CDP Data API also provides transaction history. While the Python SDK focuses on account-level operations, you can query transaction history through the REST API using `httpx`:

```python
import httpx
import os


async def get_transaction_history(
    address: str,
    network: str = "base-sepolia",
    limit: int = 10,
) -> list[dict]:
    """
    Query transaction history for an address via the CDP Data API.

    Returns a list of transaction records.
    """
    base_url = "https://api.developer.coinbase.com/v2"
    endpoint = f"{base_url}/data/{network}/address/{address}/transactions"

    headers = {
        "Authorization": f"Bearer {os.environ['CDP_API_KEY_ID']}",
        "Content-Type": "application/json",
    }

    params = {
        "limit": limit,
        "order": "desc",  # Most recent first
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(endpoint, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()

    transactions = data.get("transactions", [])

    for tx in transactions:
        print(f"Hash:   {tx.get('hash', 'N/A')}")
        print(f"From:   {tx.get('from', 'N/A')}")
        print(f"To:     {tx.get('to', 'N/A')}")
        print(f"Value:  {tx.get('value', '0')} wei")
        print(f"Status: {tx.get('status', 'unknown')}")
        print("-" * 50)

    return transactions
```

### Pagination

Balance and transaction queries that return large result sets support pagination:

```python
async def get_all_balances(account, network: str = "base-sepolia"):
    """
    Fetch all token balances, handling pagination if needed.
    """
    all_balances = []

    # The SDK handles pagination internally for list_token_balances,
    # but for REST API calls you may need to handle it manually:
    balances = await account.list_token_balances(network=network)
    all_balances.extend(balances)

    return all_balances
```

For REST API calls that require manual pagination:

```python
async def paginated_fetch(base_url: str, headers: dict) -> list[dict]:
    """Fetch all pages from a paginated CDP API endpoint."""
    all_results = []
    next_cursor = None

    async with httpx.AsyncClient() as client:
        while True:
            params = {"limit": 100}
            if next_cursor:
                params["cursor"] = next_cursor

            response = await client.get(base_url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()

            all_results.extend(data.get("data", []))

            next_cursor = data.get("next_cursor")
            if not next_cursor:
                break

    return all_results
```

---

## Part 2: Webhooks --- Real-Time Event Notifications

### What Webhooks Solve

Polling the Data API for changes is wasteful and introduces latency. If you need to know the moment a transfer lands, a token is minted, or a contract emits an event, you need push notifications. CDP Webhooks deliver onchain events to your HTTP endpoint within seconds of block confirmation.

### Webhook Event Types

CDP supports several event types that cover the most common onchain activities:

| Event Type | Description | Example Use Case |
|------------|-------------|------------------|
| `ERC20_TRANSFER` | ERC-20 token transfer (USDC, WETH, etc.) | Track incoming stablecoin payments |
| `ERC721_TRANSFER` | NFT transfer (ERC-721) | Monitor NFT collection activity |
| `WALLET_ACTIVITY` | Any transaction involving a watched address | Track all wallet movements |

Each event type can be filtered by address, contract, or other criteria to reduce noise and ensure you only receive events relevant to your application.

### Creating a Webhook

Webhooks are created through the CDP SDK. The creation call specifies what events you want, where to send them, and which network to monitor:

```python
from cdp.client.models.webhook import WebhookEventType, WebhookEventFilter
from cdp import Webhook


def create_transfer_webhook():
    """
    Create a webhook that monitors ERC-20 transfers from a specific address.

    This uses the legacy SDK webhook pattern.
    """
    wh = Webhook.create(
        notification_uri="https://your-app.com/webhooks/transfers",
        event_type=WebhookEventType.ERC20_TRANSFER,
        event_filters=[
            WebhookEventFilter(
                from_address="0x1234567890abcdef1234567890abcdef12345678"
            )
        ],
        network_id="base-mainnet",
    )

    print(f"Webhook created: {wh.id}")
    print(f"Status: {wh.status}")
    print(f"Event type: {wh.event_type}")
    print(f"Network: {wh.network_id}")

    return wh
```

You can also create webhooks that filter on the receiving end:

```python
def create_incoming_payment_webhook(monitored_address: str):
    """Monitor all incoming ERC-20 transfers TO a specific address."""
    wh = Webhook.create(
        notification_uri="https://your-app.com/webhooks/incoming-payments",
        event_type=WebhookEventType.ERC20_TRANSFER,
        event_filters=[
            WebhookEventFilter(
                to_address=monitored_address,
            )
        ],
        network_id="base-mainnet",
    )
    return wh
```

Or monitor all activity on a wallet:

```python
def create_wallet_activity_webhook(wallet_address: str):
    """Monitor ALL activity involving a wallet address."""
    wh = Webhook.create(
        notification_uri="https://your-app.com/webhooks/wallet-activity",
        event_type=WebhookEventType.WALLET_ACTIVITY,
        event_filters=[
            WebhookEventFilter(
                from_address=wallet_address,
            ),
            WebhookEventFilter(
                to_address=wallet_address,
            ),
        ],
        network_id="base-mainnet",
    )
    return wh
```

### Managing Webhooks

Once created, you can list, update, and delete webhooks:

```python
def manage_webhooks():
    """List, update, and delete webhooks."""

    # List all webhooks
    webhooks = Webhook.list()
    for wh in webhooks:
        print(f"ID: {wh.id} | Type: {wh.event_type} | Status: {wh.status}")

    # Update a webhook's notification URI
    if webhooks:
        wh = webhooks[0]
        wh.update(notification_uri="https://your-app.com/webhooks/v2/transfers")
        print(f"Updated webhook {wh.id}")

    # Delete a webhook
    if webhooks:
        wh = webhooks[0]
        wh.delete()
        print(f"Deleted webhook {wh.id}")
```

### Building a Webhook Receiver

A webhook receiver is an HTTP endpoint in your application that CDP posts event data to. Here is a production-quality receiver using FastAPI:

```python
"""
Webhook receiver endpoint.
Run with: uvicorn webhook_receiver:app --port 8080
"""

import hashlib
import hmac
import json
import logging
from datetime import datetime

from fastapi import FastAPI, Request, HTTPException

app = FastAPI(title="CDP Webhook Receiver")
logger = logging.getLogger(__name__)

# Store your webhook signing secret securely
# You receive this when creating the webhook
WEBHOOK_SIGNING_SECRET = "your-webhook-signing-secret"

# In-memory store for demo purposes. Use a database in production.
processed_events: set[str] = set()


def verify_webhook_signature(payload: bytes, signature: str, secret: str) -> bool:
    """
    Verify that the webhook payload was sent by CDP.

    CDP signs webhook payloads with HMAC-SHA256 using the signing secret
    you receive when creating the webhook. Always verify signatures in
    production to prevent spoofed events.
    """
    expected = hmac.new(
        secret.encode("utf-8"),
        payload,
        hashlib.sha256,
    ).hexdigest()

    return hmac.compare_digest(expected, signature)


@app.post("/webhooks/transfers")
async def handle_transfer_webhook(request: Request):
    """
    Receive and process ERC-20 transfer events from CDP.

    This endpoint handles:
    1. Signature verification (authenticity)
    2. Idempotency (deduplication)
    3. Event processing
    4. Error handling with appropriate HTTP responses
    """
    # --- Step 1: Read the raw payload ---
    payload = await request.body()

    # --- Step 2: Verify the signature ---
    signature = request.headers.get("X-CDP-Signature", "")
    if not verify_webhook_signature(payload, signature, WEBHOOK_SIGNING_SECRET):
        logger.warning("Invalid webhook signature received")
        raise HTTPException(status_code=401, detail="Invalid signature")

    # --- Step 3: Parse the event ---
    try:
        event = json.loads(payload)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    # --- Step 4: Check idempotency ---
    event_id = event.get("id", "")
    if event_id in processed_events:
        # Already processed --- return 200 to prevent retries
        logger.info(f"Duplicate event {event_id}, skipping")
        return {"status": "already_processed"}

    # --- Step 5: Process the event ---
    try:
        await process_transfer_event(event)
        processed_events.add(event_id)
    except Exception as e:
        logger.error(f"Error processing event {event_id}: {e}")
        # Return 500 so CDP retries the delivery
        raise HTTPException(status_code=500, detail="Processing failed")

    return {"status": "processed", "event_id": event_id}


async def process_transfer_event(event: dict):
    """
    Process an ERC-20 transfer event.

    The event payload structure for ERC20_TRANSFER:
    {
        "id": "evt_abc123",
        "type": "ERC20_TRANSFER",
        "timestamp": "2025-01-15T12:00:00Z",
        "data": {
            "from": "0xsender...",
            "to": "0xrecipient...",
            "value": "1000000",          # Raw value (USDC = 6 decimals)
            "token_address": "0xusdc...",
            "token_symbol": "USDC",
            "token_decimals": 6,
            "transaction_hash": "0xtxhash...",
            "block_number": 12345678,
            "network_id": "base-mainnet"
        }
    }
    """
    data = event.get("data", {})
    event_type = event.get("type", "UNKNOWN")

    if event_type == "ERC20_TRANSFER":
        from_addr = data.get("from", "unknown")
        to_addr = data.get("to", "unknown")
        token = data.get("token_symbol", "UNKNOWN")
        decimals = data.get("token_decimals", 18)
        raw_value = int(data.get("value", "0"))
        human_value = raw_value / (10 ** decimals)
        tx_hash = data.get("transaction_hash", "N/A")

        logger.info(
            f"Transfer: {human_value} {token} from {from_addr[:10]}... "
            f"to {to_addr[:10]}... (tx: {tx_hash[:10]}...)"
        )

        # Your business logic here:
        # - Update internal balances
        # - Send notifications
        # - Trigger downstream workflows
        # - Record in database

    else:
        logger.warning(f"Unhandled event type: {event_type}")
```

### Webhook Payload Structure

Every webhook delivery from CDP follows this general structure:

```python
# Example ERC20_TRANSFER payload
{
    "id": "evt_a1b2c3d4e5f6",
    "type": "ERC20_TRANSFER",
    "timestamp": "2025-01-15T12:34:56Z",
    "data": {
        "from": "0xSenderAddress",
        "to": "0xRecipientAddress",
        "value": "5000000",              # 5.0 USDC (6 decimals)
        "token_address": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
        "token_symbol": "USDC",
        "token_decimals": 6,
        "transaction_hash": "0xabc123...",
        "block_number": 28456789,
        "log_index": 3,
        "network_id": "base-mainnet",
    },
}

# Example ERC721_TRANSFER payload
{
    "id": "evt_f6e5d4c3b2a1",
    "type": "ERC721_TRANSFER",
    "timestamp": "2025-01-15T12:35:00Z",
    "data": {
        "from": "0xSenderAddress",
        "to": "0xRecipientAddress",
        "token_id": "42",
        "contract_address": "0xNFTContractAddress",
        "transaction_hash": "0xdef456...",
        "block_number": 28456790,
        "network_id": "base-mainnet",
    },
}
```

---

## Part 3: Best Practices

### Idempotency

Webhooks can be delivered more than once. Network issues, timeouts, or your server returning a non-200 status will trigger retries. Your handler must be idempotent --- processing the same event twice should produce the same result.

```python
import sqlite3


class IdempotentEventProcessor:
    """
    Process webhook events exactly once using a database-backed deduplication store.
    """

    def __init__(self, db_path: str = "events.db"):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS processed_events (
                event_id TEXT PRIMARY KEY,
                processed_at TEXT NOT NULL,
                result TEXT
            )
        """)
        self.conn.commit()

    def is_processed(self, event_id: str) -> bool:
        """Check if an event has already been processed."""
        cursor = self.conn.execute(
            "SELECT 1 FROM processed_events WHERE event_id = ?",
            (event_id,),
        )
        return cursor.fetchone() is not None

    def mark_processed(self, event_id: str, result: str = "ok"):
        """Mark an event as processed."""
        self.conn.execute(
            "INSERT INTO processed_events (event_id, processed_at, result) VALUES (?, ?, ?)",
            (event_id, datetime.utcnow().isoformat(), result),
        )
        self.conn.commit()

    async def process(self, event: dict) -> dict:
        """
        Process an event idempotently.

        Returns the processing result. If the event was already processed,
        returns a cached acknowledgment without re-processing.
        """
        event_id = event["id"]

        if self.is_processed(event_id):
            return {"status": "already_processed", "event_id": event_id}

        # Process the event (your business logic)
        result = await self._handle_event(event)

        self.mark_processed(event_id, result="ok")

        return {"status": "processed", "event_id": event_id, "result": result}

    async def _handle_event(self, event: dict) -> str:
        """Override this with your actual event handling logic."""
        event_type = event.get("type", "UNKNOWN")
        data = event.get("data", {})
        # ... handle the event ...
        return f"handled {event_type}"
```

### Signature Verification

Always verify webhook signatures in production. Without verification, anyone who discovers your webhook URL could send fake events to your endpoint.

```python
def verify_webhook_signature(payload: bytes, signature: str, secret: str) -> bool:
    """
    Verify a CDP webhook signature.

    Always use hmac.compare_digest() for constant-time comparison
    to prevent timing attacks.
    """
    expected = hmac.new(
        secret.encode("utf-8"),
        payload,
        hashlib.sha256,
    ).hexdigest()

    # Constant-time comparison prevents timing attacks
    return hmac.compare_digest(expected, signature)
```

Key points:

- **Use the raw payload bytes**, not the parsed JSON. Parsing and re-serializing can alter whitespace or key ordering, breaking the signature.
- **Use `hmac.compare_digest()`** instead of `==` for constant-time comparison. The `==` operator can leak information about the expected value through timing differences.
- **Store the signing secret securely.** Treat it like an API key --- environment variables or a secrets manager, never in source code.

### Retry Handling

CDP retries webhook deliveries when your endpoint returns a non-2xx status code. Your endpoint should:

1. **Return 200 quickly.** Do not perform long-running work in the request handler. Acknowledge receipt, enqueue the event for async processing, and return 200 immediately.
2. **Return 500 for transient failures.** If your processing fails due to a temporary issue (database down, external service unavailable), return 500 so CDP retries.
3. **Return 400 for permanent failures.** If the payload is malformed or the event type is not one you handle, return 400 to prevent retries.

```python
from fastapi import BackgroundTasks


@app.post("/webhooks/transfers")
async def handle_webhook(request: Request, background_tasks: BackgroundTasks):
    """
    Fast webhook handler that acknowledges immediately and processes in background.
    """
    payload = await request.body()

    # Verify signature
    signature = request.headers.get("X-CDP-Signature", "")
    if not verify_webhook_signature(payload, signature, WEBHOOK_SIGNING_SECRET):
        raise HTTPException(status_code=401, detail="Invalid signature")

    # Parse event
    try:
        event = json.loads(payload)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    # Check idempotency
    event_id = event.get("id", "")
    if event_id in processed_events:
        return {"status": "already_processed"}

    # Acknowledge immediately, process in background
    background_tasks.add_task(process_event_async, event)

    return {"status": "accepted", "event_id": event_id}


async def process_event_async(event: dict):
    """Process the event asynchronously after returning 200 to CDP."""
    try:
        await process_transfer_event(event)
        processed_events.add(event["id"])
    except Exception as e:
        logger.error(f"Background processing failed for {event['id']}: {e}")
        # Log and alert --- the event will not be retried since we already returned 200.
        # Consider a dead-letter queue for failed events.
```

### Testing Webhooks Locally

During development, your localhost is not reachable from CDP's servers. Use a tunneling service to expose your local endpoint:

```bash
# Using ngrok (https://ngrok.com)
ngrok http 8080

# This gives you a public URL like:
# https://abc123.ngrok.io
#
# Use this as the notification_uri when creating webhooks:
# notification_uri="https://abc123.ngrok.io/webhooks/transfers"
```

Alternatively, create a test endpoint that simulates webhook deliveries locally:

```python
"""
Local webhook testing utility.
Sends simulated webhook events to your local handler.
"""

import asyncio
import hashlib
import hmac
import json

import httpx


async def simulate_erc20_transfer(
    endpoint: str = "http://localhost:8080/webhooks/transfers",
    signing_secret: str = "test-secret",
):
    """Send a simulated ERC-20 transfer event to your webhook handler."""

    event = {
        "id": "evt_test_001",
        "type": "ERC20_TRANSFER",
        "timestamp": "2025-01-15T12:00:00Z",
        "data": {
            "from": "0x1111111111111111111111111111111111111111",
            "to": "0x2222222222222222222222222222222222222222",
            "value": "5000000",
            "token_address": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
            "token_symbol": "USDC",
            "token_decimals": 6,
            "transaction_hash": "0xabcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890",
            "block_number": 28456789,
            "network_id": "base-mainnet",
        },
    }

    payload = json.dumps(event).encode("utf-8")
    signature = hmac.new(
        signing_secret.encode("utf-8"),
        payload,
        hashlib.sha256,
    ).hexdigest()

    async with httpx.AsyncClient() as client:
        response = await client.post(
            endpoint,
            content=payload,
            headers={
                "Content-Type": "application/json",
                "X-CDP-Signature": signature,
            },
        )

    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

    return response


asyncio.run(simulate_erc20_transfer())
```

---

## Putting It All Together: Balance Monitor with Webhook Alerts

This example combines both the Data API and Webhooks into a monitoring system that:
1. Periodically checks balances via the Data API.
2. Receives real-time transfer notifications via webhooks.
3. Triggers alerts when thresholds are crossed.

```python
"""
Balance monitor with webhook-triggered alerts.

Combines polling (Data API) and push (Webhooks) for comprehensive monitoring.
"""

import asyncio
import json
import logging
from dataclasses import dataclass
from decimal import Decimal

from cdp import CdpClient
from cdp.client.models.webhook import WebhookEventType, WebhookEventFilter, Webhook
from fastapi import FastAPI, Request, HTTPException

logger = logging.getLogger(__name__)


@dataclass
class AlertThreshold:
    token: str
    min_balance: Decimal
    address: str


class BalanceMonitor:
    """
    Monitor wallet balances using both polling and webhook-driven updates.
    """

    def __init__(self):
        self.thresholds: list[AlertThreshold] = []
        self.cached_balances: dict[str, dict[str, Decimal]] = {}

    def add_threshold(self, address: str, token: str, min_balance: Decimal):
        """Set a minimum balance alert threshold."""
        self.thresholds.append(
            AlertThreshold(token=token, min_balance=min_balance, address=address)
        )

    async def poll_balances(self, addresses: list[str], network: str = "base-sepolia"):
        """Pull current balances from the Data API."""
        async with CdpClient() as cdp:
            for address in addresses:
                account = await cdp.evm.get_or_create_account(name=f"monitored-{address[:10]}")
                balances = await account.list_token_balances(network=network)

                self.cached_balances[address] = {}
                for balance in balances:
                    self.cached_balances[address][balance.token.symbol] = Decimal(
                        balance.amount
                    )

        self._check_thresholds()

    def handle_transfer_event(self, event: dict):
        """Update cached balances from a webhook event and check thresholds."""
        data = event.get("data", {})
        to_addr = data.get("to", "")
        from_addr = data.get("from", "")
        token = data.get("token_symbol", "")
        decimals = data.get("token_decimals", 18)
        raw_value = Decimal(data.get("value", "0"))
        value = raw_value / Decimal(10 ** decimals)

        # Update cached balance for sender (decrease)
        if from_addr in self.cached_balances:
            current = self.cached_balances[from_addr].get(token, Decimal("0"))
            self.cached_balances[from_addr][token] = current - value

        # Update cached balance for receiver (increase)
        if to_addr in self.cached_balances:
            current = self.cached_balances[to_addr].get(token, Decimal("0"))
            self.cached_balances[to_addr][token] = current + value

        self._check_thresholds()

    def _check_thresholds(self):
        """Check all thresholds and emit alerts."""
        for threshold in self.thresholds:
            address_balances = self.cached_balances.get(threshold.address, {})
            balance = address_balances.get(threshold.token, Decimal("0"))

            if balance < threshold.min_balance:
                logger.warning(
                    f"ALERT: {threshold.address[:10]}... {threshold.token} balance "
                    f"({balance}) is below threshold ({threshold.min_balance})"
                )
                # In production: send email, Slack notification, PagerDuty, etc.


# --- FastAPI webhook receiver ---

monitor = BalanceMonitor()
app = FastAPI()


@app.post("/webhooks/monitor")
async def webhook_handler(request: Request):
    payload = await request.body()
    event = json.loads(payload)

    monitor.handle_transfer_event(event)

    return {"status": "processed"}


# --- Setup ---

def setup_monitoring():
    """Configure the monitor and create webhooks."""

    treasury_address = "0xYourTreasuryAddress"

    # Set alert thresholds
    monitor.add_threshold(
        address=treasury_address,
        token="ETH",
        min_balance=Decimal("0.05"),
    )
    monitor.add_threshold(
        address=treasury_address,
        token="USDC",
        min_balance=Decimal("100.00"),
    )

    # Create webhook to get real-time transfer notifications
    wh = Webhook.create(
        notification_uri="https://your-app.com/webhooks/monitor",
        event_type=WebhookEventType.WALLET_ACTIVITY,
        event_filters=[
            WebhookEventFilter(from_address=treasury_address),
            WebhookEventFilter(to_address=treasury_address),
        ],
        network_id="base-mainnet",
    )

    print(f"Monitoring webhook created: {wh.id}")
    return wh
```

---

## Key Takeaways

1. **`list_token_balances`** returns all tokens held by an account on a given network. Use it for portfolio views, balance checks before transfers, and threshold monitoring.

2. **Transaction history** is available via the CDP REST API. Query by address and network to retrieve recent transactions with full details.

3. **Webhooks** deliver real-time onchain events to your HTTP endpoint. Supported event types include `ERC20_TRANSFER`, `ERC721_TRANSFER`, and `WALLET_ACTIVITY`.

4. **Webhook creation** requires a public `notification_uri`, an `event_type`, optional `event_filters`, and a `network_id`. Use ngrok or similar tools during development.

5. **Idempotency is mandatory.** Webhooks can be delivered multiple times. Track processed event IDs in a persistent store and skip duplicates.

6. **Verify signatures** on every webhook delivery. Use `hmac.compare_digest()` for constant-time comparison of the HMAC-SHA256 signature.

7. **Return 200 quickly.** Acknowledge webhook receipt immediately and process events asynchronously to avoid timeouts and unnecessary retries.

8. **Combine pull and push.** Use the Data API for on-demand queries and current state, webhooks for real-time change notifications. The two patterns complement each other.

---

## Exercises

This module includes three exercises in `exercises/python/11-data-api-and-webhooks/`:

| Exercise | File | Objective |
|----------|------|-----------|
| 1 | `ex01_query_balances.py` | Query token balances for an account across networks |
| 2 | `ex02_transaction_history.py` | Retrieve and parse transaction history via the REST API |
| 3 | `ex03_webhook_setup.py` | Create a webhook and build a receiver endpoint |

Run the tests:

```bash
pytest tests/python/test_11_data_api.py -v
```

---

## Further Reading

- [CDP Data API Overview](https://docs.cdp.coinbase.com/data/get-started/overview)
- [Webhooks API Documentation](https://docs.cdp.coinbase.com/server-wallets/v1/introduction/welcome)
- [Base Sepolia Explorer](https://sepolia.basescan.org/) --- Verify transactions and events on testnet
- [ngrok](https://ngrok.com) --- Expose localhost for webhook testing

---

## Next Steps

Proceed to **[Module 12: Capstone Project](../12-capstone-project/README.md)** to build a complete CDP-powered application that combines everything you have learned.
