# Module 01: SDK Fundamentals

## Objective

Master CDP SDK client configuration, async patterns, and error handling for production-grade applications.

## Prerequisites

- [Module 00: Setup](../00-setup/README.md) completed

## Concepts

### Client Configuration

**Python** — Async context manager with connection pooling:
```python
from cdp import CdpClient

async with CdpClient() as cdp:
    account = await cdp.evm.create_account()
```

**TypeScript** — Standard instantiation:
```typescript
import { CdpClient } from "@coinbase/cdp-sdk";
const cdp = new CdpClient();
const account = await cdp.evm.createAccount();
```

Both read credentials from environment variables automatically. You can also pass them directly (not recommended for production).

### Async Patterns (Python)

The Python SDK is async-first. Key rules:
- Create the client once (connection pooling)
- Always use `async with` for cleanup
- All SDK calls must be `await`ed

### Error Handling

| Status | Meaning | Solution |
|--------|---------|----------|
| 401 | Invalid API key | Check `.env` credentials |
| 403 | Insufficient permissions | Check CDP Portal permissions |
| 429 | Rate limited | Implement backoff/retry |
| 500 | Server error | Retry with exponential backoff |

## Exercises

| # | Exercise | Description |
|---|----------|-------------|
| 01 | Configure Client | Create and configure a CDP client with proper lifecycle |
| 02 | Error Handling | Handle common CDP API failure scenarios |
| 03 | Async Patterns | Concurrent requests and proper cleanup |

## Next Module

[Module 02: Accounts & Wallets →](../02-accounts-and-wallets/README.md)
