# CDP Learning Path

A structured roadmap for mastering the Coinbase Developer Platform. Designed for advanced developers, this curriculum covers 13 modules from SDK fundamentals to building complete CDP-powered applications.

Every exercise is available in **both Python and TypeScript**. Work in your preferred language or compare implementations side-by-side.

**Total estimated time: ~6 hours**
**Total exercises: 38 per language (76 across both)**

---

## Roadmap

```
00 Setup
  └── 01 SDK Fundamentals
        ├── 02 Accounts & Wallets
        │     ├── 03 Transactions & Transfers
        │     │     ├── 04 Token Operations
        │     │     └── 05 Smart Accounts
        │     ├── 06 Staking
        │     └── 10 Payments & Onramp
        ├── 07 AgentKit Fundamentals
        │     └── 08 AgentKit Actions
        │           └── 09 AgentKit Frameworks
        └── 11 Data API & Webhooks
              └── 12 Capstone Project (requires all)
```

---

## Module 00: Setup & Verification

**Estimated time:** 15 minutes
**Prerequisites:** None
**Exercises:** 2

### What You'll Learn
- Installing the CDP Python and TypeScript SDKs
- Configuring API credentials
- Verifying connectivity to Base Sepolia testnet

### Exercises
1. Verify your installation and environment
2. Make your first CDP API call

---

## Module 01: SDK Fundamentals

**Estimated time:** 30 minutes
**Prerequisites:** Module 00
**Exercises:** 3

### What You'll Learn
- How the CDP SDK is structured (async-first in Python, Promise-based in TypeScript)
- Configuring the CDP client with environment variables
- Error handling patterns for API calls
- Working with async/await in both languages

### Exercises
1. Configure the CDP client
2. Handle API errors gracefully
3. Work with async patterns

---

## Module 02: Accounts & Wallets

**Estimated time:** 45 minutes
**Prerequisites:** Module 01
**Exercises:** 4

### What You'll Learn
- Creating EVM accounts on Base Sepolia
- Creating Solana accounts
- Importing existing accounts
- Setting up account policies for transaction governance

### Exercises
1. Create an EVM account
2. Create a Solana account
3. Import an existing account
4. Configure account policies

---

## Module 03: Transactions & Transfers

**Estimated time:** 45 minutes
**Prerequisites:** Module 02
**Exercises:** 4

### What You'll Learn
- Requesting testnet funds from the CDP faucet
- Sending ETH between accounts
- Transferring ERC-20 tokens (USDC)
- Executing batch transfers

### Exercises
1. Request faucet funds
2. Send ETH between accounts
3. Send USDC tokens
4. Execute batch transfers

---

## Module 04: Token Operations

**Estimated time:** 45 minutes
**Prerequisites:** Module 03
**Exercises:** 4

### What You'll Learn
- Querying token balances across networks
- Executing token swaps with CDP's swap API
- Using quote-then-execute workflows for better control
- Sponsoring gas with paymasters for gasless swaps

### Exercises
1. Query token balances
2. Execute a token swap
3. Use quote-then-execute workflow
4. Perform a gasless swap with gas sponsorship

---

## Module 05: Smart Accounts

**Estimated time:** 45 minutes
**Prerequisites:** Module 03
**Exercises:** 3

### What You'll Learn
- What ERC-4337 account abstraction is
- Creating smart accounts on Base
- Sending user operations
- Batching multiple calls in a single transaction

### Exercises
1. Create a smart account
2. Send user operations
3. Batch multiple calls

---

## Module 06: Staking

**Estimated time:** 30 minutes
**Prerequisites:** Module 02
**Exercises:** 3

### What You'll Learn
- How staking works on CDP
- Building staking operations
- Staking ETH on testnet
- Tracking staking rewards

### Exercises
1. Explore staking context and validators
2. Stake ETH
3. Query staking rewards

---

## Module 07: AgentKit Fundamentals

**Estimated time:** 45 minutes
**Prerequisites:** Module 01, OpenAI API key
**Exercises:** 3

### What You'll Learn
- What AgentKit is and its architecture
- Configuring wallet providers for agents
- Building a basic AI agent with blockchain capabilities

### Exercises
1. Set up AgentKit
2. Configure wallet providers
3. Build a basic agent

---

## Module 08: AgentKit Actions

**Estimated time:** 45 minutes
**Prerequisites:** Module 07
**Exercises:** 3

### What You'll Learn
- Using built-in onchain actions
- Creating custom action providers
- Building multi-action agents

### Exercises
1. Use built-in actions
2. Create a custom action provider
3. Build a multi-action agent

---

## Module 09: AgentKit Frameworks

**Estimated time:** 30 minutes
**Prerequisites:** Module 08
**Exercises:** 2

### What You'll Learn
- Integrating AgentKit with LangChain (both languages)
- Using the OpenAI Agents SDK with AgentKit (Python)
- Using the Vercel AI SDK with AgentKit (TypeScript)

### Exercises
1. Build a LangChain agent
2. Build an OpenAI Agents SDK agent (Python) / Vercel AI SDK agent (TypeScript)

> **Note:** Exercise 2 differs by language, reflecting the framework integrations each SDK supports.

---

## Module 10: Payments & Onramp

**Estimated time:** 30 minutes
**Prerequisites:** Module 02
**Exercises:** 3

### What You'll Learn
- Generating onramp URLs for fiat-to-crypto conversion
- Building an x402 payment server
- Building an x402 payment client

### Exercises
1. Generate an onramp URL
2. Build an x402 server
3. Build an x402 client

---

## Module 11: Data API & Webhooks

**Estimated time:** 30 minutes
**Prerequisites:** Module 01
**Exercises:** 3

### What You'll Learn
- Querying wallet balances via the Data API
- Retrieving transaction history
- Setting up webhooks for real-time notifications

### Exercises
1. Query balances
2. Retrieve transaction history
3. Set up webhooks

---

## Module 12: Capstone Project

**Estimated time:** 60 minutes
**Prerequisites:** All previous modules
**Exercises:** 1

### What You'll Learn
- Combining everything into a complete CDP-powered application
- Architectural patterns for production applications
- Best practices for error handling, security, and testing

### Exercise
- Build a complete application using multiple CDP features

---

## Track Options

Pick a track based on your goals. All tracks are available in Python, TypeScript, or both.

| Track | Modules | Time |
|-------|---------|------|
| **DeFi** | 00 → 01 → 02 → 03 → 04 → 05 → 06 | ~4 hrs |
| **AI Agents** | 00 → 01 → 02 → 07 → 08 → 09 | ~3 hrs |
| **Payments** | 00 → 01 → 02 → 03 → 10 | ~2.5 hrs |
| **Full Curriculum** | All modules in order | ~6 hrs |

---

## CDP Resources

- [CDP Documentation](https://docs.cdp.coinbase.com/)
- [CDP Python SDK (PyPI)](https://pypi.org/project/cdp-sdk/) - v1.39.1
- [CDP TypeScript SDK (npm)](https://www.npmjs.com/package/@coinbase/cdp-sdk) - v1.40.1
- [AgentKit Documentation](https://docs.cdp.coinbase.com/agent-kit/welcome)
- [Server Wallet v2 Guide](https://docs.cdp.coinbase.com/server-wallets/v2/introduction/welcome)
- [Base Sepolia Explorer](https://sepolia.basescan.org/)
- [CDP Portal](https://portal.cdp.coinbase.com/)
