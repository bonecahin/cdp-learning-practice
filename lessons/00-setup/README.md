# Module 00: Environment Setup & Verification

## Objective

Configure your development environment for CDP development in both Python and TypeScript, verify API connectivity, and make your first SDK call.

## Prerequisites

- Python 3.10+ installed
- Node.js 22+ installed
- A [CDP Portal](https://portal.cdp.coinbase.com/) account with API keys
- VS Code (recommended)

## Concepts

### CDP API Keys

CDP uses API key pairs for authentication:

- **API Key ID** — Identifies your application
- **API Key Secret** — Signs requests (keep this private)
- **Wallet Secret** — Encrypts wallet data at rest (optional but recommended)

Both SDKs automatically read `CDP_API_KEY_ID`, `CDP_API_KEY_SECRET`, and `CDP_WALLET_SECRET` from environment variables or a `.env` file.

### SDK Architecture

- **Python (`cdp-sdk`)**: Async-first design — `async with CdpClient() as cdp:`
- **TypeScript (`@coinbase/cdp-sdk`)**: Standard instantiation — `new CdpClient()`

Both expose the same namespaces: `cdp.evm`, `cdp.solana`, `cdp.policies`, `cdp.end_user`/`cdp.endUser`

### Networks

All exercises use **Base Sepolia** (testnet) by default — no real funds at risk, free testnet ETH via faucet.

## Exercises

| # | Exercise | Description |
|---|----------|-------------|
| 01 | Verify Installation | Confirm SDK packages are installed and importable |
| 02 | First API Call | Create a CDP client and make your first API call |

## Next Module

[Module 01: SDK Fundamentals →](../01-sdk-fundamentals/README.md)
