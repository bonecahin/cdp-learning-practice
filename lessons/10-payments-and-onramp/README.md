# Module 10: Payments and Onramp

## Overview

CDP provides two distinct payment primitives that solve different sides of the crypto adoption problem:

- **Onramp** converts fiat currency (USD, EUR, etc.) into crypto assets. It generates a URL that opens Coinbase's hosted purchase flow, allowing users to buy crypto with credit cards, debit cards, or bank transfers and receive it directly in their wallet.
- **x402** revives the HTTP 402 Payment Required status code for stablecoin micropayments. It enables per-request billing over standard HTTP, where clients pay for resources with USDC on Base or Solana --- no subscriptions, no API keys, no invoices.

Together, these cover the full payment lifecycle: getting funds onchain (Onramp) and spending them programmatically (x402).

**Prerequisites:** Module 02 (Accounts and Wallets)
**Estimated time:** 30 minutes

---

## Part 1: Onramp --- Fiat to Crypto

### How Onramp Works

Onramp is not a widget you embed or a smart contract you call. It is a URL redirect. You construct a parameterized URL pointing to Coinbase's hosted onramp experience. When a user opens that URL, they see the Coinbase purchase flow (asset selection, payment method, KYC if needed) and upon completion, the purchased crypto is sent directly to the destination address you specified.

The flow looks like this:

```
Your App                         Coinbase Onramp
   |                                    |
   |  1. Generate onramp URL            |
   |  (destination address, asset,      |
   |   network, amount)                 |
   |                                    |
   |  2. Redirect user ─────────────────>
   |                                    |
   |                        3. User completes
   |                           purchase flow
   |                           (payment method,
   |                            KYC, confirm)
   |                                    |
   |  4. Crypto deposited  <────────────|
   |     to destination address         |
   |                                    |
```

This is a non-custodial pattern. Your application never touches the user's fiat funds. Coinbase handles compliance, payment processing, and the actual crypto transfer. You just provide the destination.

### Generating an Onramp URL with AgentKit

AgentKit includes an `onramp` action provider that wraps the URL generation logic. If you are building an AI agent with blockchain capabilities, this is the simplest integration path.

```python
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpEvmWalletProvider,
    CdpEvmWalletProviderConfig,
    onramp_action_provider,
)

# Configure the wallet provider
wallet_config = CdpEvmWalletProviderConfig(network_id="base-sepolia")
wallet_provider = CdpEvmWalletProvider(wallet_config)

# Build AgentKit with the onramp action provider
agentkit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
    action_providers=[onramp_action_provider()],
))

# The agent now has access to the "get_onramp_buy_url" action.
# When invoked (by an LLM or directly), it generates a URL like:
# https://pay.coinbase.com/buy/select-asset?appId=...&addresses={"0x...":["base"]}
#   &assets=["USDC"]&presetFiatAmount=50&defaultPaymentMethod=CARD
```

The `get_onramp_buy_url` action accepts parameters that control the generated URL:

| Parameter | Description | Example |
|-----------|-------------|---------|
| Destination address | The wallet address to receive crypto | `0xabc123...` (pulled from wallet provider) |
| Asset | Which crypto asset to purchase | `ETH`, `USDC`, `BTC` |
| Network | Which blockchain network to deliver on | `base`, `ethereum`, `solana` |
| Amount | Preset fiat amount in USD | `50`, `100`, `500` |

### Generating an Onramp URL Directly

You do not need AgentKit to generate an onramp URL. The URL follows a documented format that you can construct yourself:

```python
from urllib.parse import urlencode, quote
import json


def generate_onramp_url(
    destination_address: str,
    network: str = "base",
    asset: str = "USDC",
    fiat_amount: int = 50,
    app_id: str = "your-cdp-project-id",
) -> str:
    """Generate a Coinbase Onramp URL for fiat-to-crypto conversion."""

    # The addresses parameter maps addresses to their supported networks
    addresses = json.dumps({destination_address: [network]})

    params = {
        "appId": app_id,
        "addresses": addresses,
        "assets": json.dumps([asset]),
        "presetFiatAmount": str(fiat_amount),
        "defaultPaymentMethod": "CARD",
    }

    base_url = "https://pay.coinbase.com/buy/select-asset"
    return f"{base_url}?{urlencode(params, quote_via=quote)}"


# Usage
url = generate_onramp_url(
    destination_address="0x1234567890abcdef1234567890abcdef12345678",
    network="base",
    asset="USDC",
    fiat_amount=100,
)
print(f"Send user to: {url}")
```

### Onramp in Practice

A typical integration flow in a web application:

```python
import asyncio
from cdp import CdpClient


async def create_funded_account():
    """Create an account and generate a funding URL for the user."""
    async with CdpClient() as cdp:
        # Create an account to receive funds
        account = await cdp.evm.create_account()

        # Generate onramp URL targeting this account
        onramp_url = generate_onramp_url(
            destination_address=account.address,
            network="base",
            asset="USDC",
            fiat_amount=50,
        )

        print(f"Account: {account.address}")
        print(f"Fund it: {onramp_url}")

        return account, onramp_url


asyncio.run(create_funded_account())
```

> **Note:** Onramp URLs open in the user's browser. They go through Coinbase's hosted flow, which includes identity verification for first-time users. The purchased crypto typically arrives within a few minutes, though bank transfers can take longer.

---

## Part 2: x402 --- Stablecoin Payments over HTTP

### What is x402?

HTTP status code 402 --- Payment Required --- has been reserved since HTTP/1.1 was defined in 1997. It was never standardized because there was no internet-native payment protocol to back it. Nearly three decades later, stablecoins on fast L2 networks provide exactly that.

x402 is a protocol that uses HTTP 402 to enable machine-to-machine stablecoin payments. When a client requests a paid resource, the server responds with a 402 status code and payment details. The client creates and signs a stablecoin transfer, sends the payment receipt back to the server, and the server delivers the resource. The entire round-trip happens in a single HTTP request-response cycle.

### How x402 Works

The protocol flow has four steps:

```
Client                              Server                          Blockchain
  |                                    |                                |
  |  1. GET /api/premium-data          |                                |
  |  ─────────────────────────────────>|                                |
  |                                    |                                |
  |  2. 402 Payment Required           |                                |
  |     X-Payment: {                   |                                |
  |       amount: "100000",            |  (100000 units = $0.10 USDC)  |
  |       asset: "USDC",              |                                |
  |       network: "eip155:8453",      |  (Base mainnet)               |
  |       payTo: "0xserver..."         |                                |
  |     }                              |                                |
  |  <─────────────────────────────────|                                |
  |                                    |                                |
  |  3. Construct & sign USDC transfer |                                |
  |     to 0xserver for $0.10          |                                |
  |                                    |                                |
  |  4. GET /api/premium-data          |                                |
  |     X-Payment: {signed_tx_receipt} |                                |
  |  ─────────────────────────────────>|                                |
  |                                    |  5. Verify payment ───────────>|
  |                                    |     (or verify locally)        |
  |                                    |  <─────────────────────────────|
  |  6. 200 OK                         |                                |
  |     {premium data payload}         |                                |
  |  <─────────────────────────────────|                                |
  |                                    |                                |
```

Key characteristics:

- **Atomic:** Payment and resource delivery happen in the same HTTP exchange. No out-of-band settlement.
- **Stateless:** Each request is independent. No sessions, no accounts, no balances to track.
- **Stablecoin-denominated:** Prices are in USDC (or EURC), eliminating volatility risk.
- **Network-agnostic:** Works on any supported chain. Base and Solana are the primary networks.

### CAIP-2 Network Identifiers

x402 uses [CAIP-2](https://github.com/ChainAgnostic/CAIPs/blob/main/CAIPs/caip-2.md) (Chain Agnostic Improvement Proposal) identifiers to specify networks. These are universal chain identifiers that work across ecosystems:

| CAIP-2 Identifier | Network | Notes |
|-------------------|---------|-------|
| `eip155:8453` | Base Mainnet | Primary EVM network for x402 |
| `eip155:84532` | Base Sepolia | Testnet |
| `eip155:1` | Ethereum Mainnet | Higher gas costs |
| `solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp` | Solana Mainnet | Low-cost alternative |

For most x402 use cases, `eip155:8453` (Base Mainnet) is the recommended network due to low transaction fees (typically under $0.01) and fast finality.

### x402 Pricing

x402 operates on a usage-based model:

| Tier | Volume | Cost per Transaction |
|------|--------|---------------------|
| Free | First 1,000 tx/month | $0.00 |
| Standard | 1,001+ tx/month | $0.001 per tx |

These are x402 protocol fees charged by CDP, separate from the actual stablecoin payment amounts. The pricing applies to both Base and Solana networks.

### Building an x402 Server

An x402 server is a standard HTTP server that gates resources behind payment. The `x402` Python package handles the protocol mechanics --- you define what costs what, and the middleware handles the 402 responses and payment verification.

```bash
pip install x402
```

Here is a complete x402 server using FastAPI:

```python
"""
x402 Payment Server
Serves premium data behind stablecoin micropayment walls.
"""

import uvicorn
from fastapi import FastAPI, Request
from x402.fastapi import paywall_middleware


app = FastAPI(title="x402 Premium API")

# The address that receives payments
FACILITATOR_URL = "https://x402.org/facilitator"
PAYMENT_ADDRESS = "0xYourServerWalletAddress"

# Apply x402 middleware to the app
# This intercepts requests to protected routes and handles the 402 flow
paywall_middleware(
    app,
    facilitator_url=FACILITATOR_URL,
    network="eip155:8453",         # Base mainnet
    pay_to=PAYMENT_ADDRESS,
)


# Unprotected route --- no payment required
@app.get("/api/health")
async def health():
    return {"status": "ok"}


# Protected route --- costs $0.001 per request
@app.get(
    "/api/premium-data",
    response_model=dict,
    openapi_extra={
        "x-402-payment": {
            "amount": "1000",      # 1000 USDC units = $0.001
            "asset": "USDC",
            "network": "eip155:8453",
        }
    },
)
async def premium_data():
    """Returns premium market data. Requires x402 payment."""
    return {
        "data": {
            "eth_price": 3245.67,
            "btc_price": 97123.45,
            "gas_price_gwei": 0.004,
            "timestamp": "2025-01-15T12:00:00Z",
        }
    }


# Protected route --- costs $0.01 per request
@app.get(
    "/api/analysis",
    response_model=dict,
    openapi_extra={
        "x-402-payment": {
            "amount": "10000",     # 10000 USDC units = $0.01
            "asset": "USDC",
            "network": "eip155:8453",
        }
    },
)
async def analysis(query: str = "market overview"):
    """Returns AI-generated market analysis. Requires x402 payment."""
    return {
        "query": query,
        "analysis": f"Detailed analysis for: {query}",
        "confidence": 0.87,
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8402)
```

Key points about the server implementation:

1. **`paywall_middleware`** intercepts incoming requests. If a route has `x-402-payment` metadata and the request does not include a valid payment header, the middleware responds with 402 and the payment requirements.
2. **`facilitator_url`** points to the x402 facilitator service that verifies payments. The public facilitator at `https://x402.org/facilitator` works for standard use cases.
3. **Payment amounts** are in the smallest unit of the stablecoin. USDC has 6 decimals, so `1000` = $0.001 and `1000000` = $1.00.
4. **`pay_to`** is the address that receives the stablecoin payments. This should be an account you control.

### Server Configuration with Express (Alternative)

If you want to understand the raw protocol without middleware, here is what the server must do:

```python
"""
Manual x402 server implementation showing the raw protocol.
Use the middleware version above for production --- this is for understanding.
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


app = FastAPI()

PAYMENT_ADDRESS = "0xYourServerWalletAddress"
PRICE_USDC_UNITS = "1000"  # $0.001 in USDC (6 decimals)


@app.get("/api/premium-data")
async def premium_data(request: Request):
    # Check if the request includes a payment header
    payment_header = request.headers.get("X-Payment")

    if not payment_header:
        # No payment --- respond with 402 and payment requirements
        return JSONResponse(
            status_code=402,
            content={
                "error": "Payment Required",
                "payment": {
                    "amount": PRICE_USDC_UNITS,
                    "asset": "USDC",
                    "network": "eip155:8453",
                    "payTo": PAYMENT_ADDRESS,
                    "facilitator": "https://x402.org/facilitator",
                },
            },
            headers={
                "X-Payment-Required": "true",
            },
        )

    # Payment header present --- verify it
    is_valid = await verify_payment(payment_header)

    if not is_valid:
        return JSONResponse(
            status_code=402,
            content={"error": "Invalid payment"},
        )

    # Payment verified --- serve the resource
    return {"data": {"eth_price": 3245.67, "source": "premium"}}


async def verify_payment(payment_header: str) -> bool:
    """
    Verify the payment with the facilitator service.
    In production, the middleware handles this for you.
    """
    import httpx

    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://x402.org/facilitator/verify",
            json={"payment": payment_header},
        )
        return response.status_code == 200
```

### Building an x402 Client

A client that pays for x402-protected resources needs to:

1. Make a request to the protected endpoint.
2. Detect the 402 response and extract payment details.
3. Construct and sign a stablecoin transfer for the required amount.
4. Retry the request with the payment proof in the `X-Payment` header.

#### Using AgentKit's HTTP Action Provider

The simplest way to build an x402 client is with AgentKit's built-in `http` action provider. It automatically handles the 402 negotiation:

```python
"""
x402 client using AgentKit's HTTP action provider.
The agent automatically detects 402 responses and pays with USDC.
"""

from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpEvmWalletProvider,
    CdpEvmWalletProviderConfig,
    http_action_provider,
)


async def setup_paying_agent():
    """Configure an AgentKit instance that can make x402 payments."""
    wallet_config = CdpEvmWalletProviderConfig(
        network_id="base-mainnet",  # x402 operates on mainnet
    )
    wallet_provider = CdpEvmWalletProvider(wallet_config)

    agentkit = AgentKit(AgentKitConfig(
        wallet_provider=wallet_provider,
        action_providers=[http_action_provider()],
    ))

    return agentkit


# When integrated with an LLM framework (LangChain, OpenAI Agents SDK),
# the agent can be instructed to:
# "Fetch the premium data from http://localhost:8402/api/premium-data"
#
# The http action provider will:
# 1. Make the GET request
# 2. Receive the 402 response
# 3. Automatically sign a USDC payment
# 4. Retry with the payment header
# 5. Return the premium data to the agent
```

#### Manual x402 Client

For non-agent use cases, here is a manual client implementation:

```python
"""
Manual x402 client implementation.
Handles the 402 negotiation loop directly.
"""

import asyncio
import json
import httpx
from cdp import CdpClient


async def fetch_with_payment(url: str) -> dict:
    """
    Fetch a resource, automatically paying if the server requires x402 payment.

    Returns the response data from the server after successful payment.
    """
    async with CdpClient() as cdp:
        # Create (or retrieve) a funded account
        account = await cdp.evm.create_account()

        async with httpx.AsyncClient() as http:
            # Step 1: Initial request
            response = await http.get(url)

            if response.status_code != 402:
                # No payment required --- return the data directly
                return response.json()

            # Step 2: Extract payment requirements from 402 response
            payment_info = response.json().get("payment", {})
            amount = payment_info["amount"]
            pay_to = payment_info["payTo"]
            asset = payment_info.get("asset", "USDC")
            network = payment_info.get("network", "eip155:8453")

            print(f"Payment required: {amount} {asset} units to {pay_to}")
            print(f"Network: {network}")

            # Step 3: Execute the payment
            # Transfer USDC to the server's payment address
            tx_hash = await account.transfer(
                to=pay_to,
                amount=int(amount),
                token="usdc",
                network="base-mainnet",
            )

            print(f"Payment sent: {tx_hash}")

            # Step 4: Retry with payment proof
            response = await http.get(
                url,
                headers={
                    "X-Payment": json.dumps({
                        "transaction_hash": tx_hash,
                        "network": network,
                    }),
                },
            )

            if response.status_code == 200:
                print("Resource unlocked successfully")
                return response.json()
            else:
                raise Exception(
                    f"Payment accepted but resource not delivered: {response.status_code}"
                )


async def main():
    data = await fetch_with_payment("http://localhost:8402/api/premium-data")
    print(f"Premium data: {json.dumps(data, indent=2)}")


asyncio.run(main())
```

### x402 Use Cases

x402 is designed for scenarios where traditional billing models are too heavy:

**Per-request API billing.** Charge exactly for what is consumed. No rate limit tiers, no monthly minimums, no overages. Each request costs a fixed stablecoin amount.

```python
# Price different endpoints differently
PRICING = {
    "/api/price-feed": "100",       # $0.0001 per request
    "/api/historical": "1000",      # $0.001 per request
    "/api/ai-analysis": "10000",    # $0.01 per request
    "/api/full-report": "100000",   # $0.10 per request
}
```

**AI agent payments.** Autonomous agents that need to pay for resources without human intervention. An AI agent with a funded wallet can access any x402-protected API automatically.

```python
# An AI research agent that pays for premium data sources
# Agent workflow:
# 1. User asks: "What's the current market sentiment?"
# 2. Agent identifies it needs premium data
# 3. Agent pays $0.001 via x402 to fetch sentiment API
# 4. Agent synthesizes response from paid data
# 5. Total cost: $0.001 (vs. $99/month subscription)
```

**Content paywalls.** Serve premium content to anyone who can pay, without requiring user accounts:

```python
@app.get(
    "/article/{article_id}",
    openapi_extra={
        "x-402-payment": {
            "amount": "50000",     # $0.05 per article
            "asset": "USDC",
            "network": "eip155:8453",
        }
    },
)
async def get_article(article_id: str):
    article = await load_article(article_id)
    return {"title": article.title, "content": article.full_text}
```

**Metered compute.** Charge for GPU time, database queries, or any compute-intensive operation on a per-use basis:

```python
@app.post(
    "/api/generate-image",
    openapi_extra={
        "x-402-payment": {
            "amount": "50000",     # $0.05 per image generation
            "asset": "USDC",
            "network": "eip155:8453",
        }
    },
)
async def generate_image(prompt: str):
    image_url = await run_image_model(prompt)
    return {"image_url": image_url}
```

---

## Complete Example: Paywall API

This example ties everything together --- a server that gates a premium endpoint behind x402 payment, and a client that pays for access.

### Server (`paywall_server.py`)

```python
"""
Complete x402 paywall server.
Run with: uvicorn paywall_server:app --port 8402
"""

import uvicorn
from fastapi import FastAPI
from x402.fastapi import paywall_middleware


app = FastAPI(title="Premium Data API")

# Server wallet that receives payments
PAYMENT_ADDRESS = "0xYourPaymentWalletAddress"

# Apply x402 middleware
paywall_middleware(
    app,
    facilitator_url="https://x402.org/facilitator",
    network="eip155:8453",
    pay_to=PAYMENT_ADDRESS,
)


@app.get("/api/public/status")
async def public_status():
    """Free endpoint --- no payment needed."""
    return {"status": "operational", "version": "1.0.0"}


@app.get(
    "/api/premium/market-data",
    openapi_extra={
        "x-402-payment": {
            "amount": "1000",          # $0.001
            "asset": "USDC",
            "network": "eip155:8453",
        }
    },
)
async def market_data():
    """Premium market data. Costs $0.001 per request."""
    return {
        "prices": {
            "ETH": {"usd": 3245.67, "change_24h": 2.4},
            "BTC": {"usd": 97123.45, "change_24h": -0.8},
            "SOL": {"usd": 185.23, "change_24h": 5.1},
        },
        "gas": {"base_gwei": 0.004, "eth_gwei": 12.3},
        "defi": {
            "total_tvl": "95.2B",
            "base_tvl": "12.8B",
        },
    }


@app.get(
    "/api/premium/wallet-score",
    openapi_extra={
        "x-402-payment": {
            "amount": "5000",          # $0.005
            "asset": "USDC",
            "network": "eip155:8453",
        }
    },
)
async def wallet_score(address: str):
    """Analyze a wallet's onchain reputation. Costs $0.005 per query."""
    return {
        "address": address,
        "score": 87,
        "activity_level": "high",
        "first_seen": "2023-03-15",
        "total_transactions": 1423,
        "unique_protocols": 18,
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8402)
```

### Client (`paywall_client.py`)

```python
"""
Complete x402 paywall client using AgentKit.
Automatically handles payment for protected endpoints.
"""

import asyncio
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpEvmWalletProvider,
    CdpEvmWalletProviderConfig,
    http_action_provider,
)


async def main():
    # Set up a wallet provider on Base mainnet (where payments happen)
    wallet_config = CdpEvmWalletProviderConfig(network_id="base-mainnet")
    wallet_provider = CdpEvmWalletProvider(wallet_config)

    # Build AgentKit with HTTP action support
    agentkit = AgentKit(AgentKitConfig(
        wallet_provider=wallet_provider,
        action_providers=[http_action_provider()],
    ))

    print(f"Agent wallet: {wallet_provider.get_address()}")
    print(f"Ensure this wallet has USDC on Base for payments.\n")

    # Get available actions
    actions = agentkit.get_actions()
    http_get_action = None
    for action in actions:
        if action.name == "http_get":
            http_get_action = action
            break

    if not http_get_action:
        print("ERROR: http_get action not found")
        return

    # Call the free endpoint
    print("--- Free Endpoint ---")
    result = await http_get_action.invoke({
        "url": "http://localhost:8402/api/public/status"
    })
    print(f"Response: {result}\n")

    # Call the paid endpoint --- AgentKit handles 402 negotiation
    print("--- Paid Endpoint ($0.001) ---")
    result = await http_get_action.invoke({
        "url": "http://localhost:8402/api/premium/market-data"
    })
    print(f"Response: {result}\n")

    # Call another paid endpoint
    print("--- Paid Endpoint ($0.005) ---")
    address = "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
    result = await http_get_action.invoke({
        "url": f"http://localhost:8402/api/premium/wallet-score?address={address}"
    })
    print(f"Response: {result}")


asyncio.run(main())
```

---

## Key Takeaways

1. **Onramp** is a URL redirect to Coinbase's hosted purchase flow. You provide the destination address, asset, and network. Coinbase handles payment processing, compliance, and delivery.

2. **x402** uses HTTP 402 to enable per-request stablecoin micropayments. The protocol is stateless, atomic, and works without user accounts.

3. **USDC amounts** in x402 use the token's smallest unit (6 decimals). `1000` units = $0.001. `1000000` units = $1.00.

4. **Base (eip155:8453)** is the recommended network for x402 due to low fees and fast finality.

5. **AgentKit integration** makes both Onramp and x402 accessible to AI agents through action providers (`onramp_action_provider` and `http_action_provider`).

6. **The free tier** covers the first 1,000 x402 transactions per month. Beyond that, the protocol fee is $0.001 per transaction.

---

## Exercises

This module includes three exercises in `exercises/python/10-payments-and-onramp/`:

| Exercise | File | Objective |
|----------|------|-----------|
| 1 | `ex01_onramp_url.py` | Generate an onramp URL for a new account |
| 2 | `ex02_x402_server.py` | Build an x402 paywall server with FastAPI |
| 3 | `ex03_x402_client.py` | Build a client that pays for x402-protected resources |

Run the tests:

```bash
pytest tests/python/test_10_payments.py -v
```

---

## Further Reading

- [CDP Onramp Documentation](https://docs.cdp.coinbase.com/onramp-&-offramp/introduction/welcome)
- [x402 Protocol Specification](https://docs.cdp.coinbase.com/x402/welcome)
- [x402.org](https://x402.org) --- Public facilitator and protocol reference
- [AgentKit HTTP Action Provider](https://docs.cdp.coinbase.com/agent-kit/core-concepts/agents-actions)
- [CAIP-2 Chain Identifiers](https://github.com/ChainAgnostic/CAIPs/blob/main/CAIPs/caip-2.md)

---

## Next Steps

Proceed to **[Module 11: Data API and Webhooks](../11-data-api-and-webhooks/README.md)** to learn how to query onchain data and set up real-time event notifications.
