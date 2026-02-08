# Capstone Project: CDP Portfolio Manager

## Overview

Build a complete, production-style application using everything you've learned across all modules. This is an open-ended project — there's no single correct solution.

## Requirements

### Core Features (Required)
1. **Multi-account management** — Create, name, and track multiple EVM accounts
2. **Balance monitoring** — Query and display balances across all accounts
3. **Token transfers** — Move tokens between your managed accounts
4. **Token swaps** — Execute swaps using the quote-then-execute pattern

### Advanced Features (Pick at least one)
5. **Smart account integration** — Use a smart account for gasless or batched operations
6. **AgentKit interface** — Build an AI agent that can manage the portfolio via natural language
7. **Policy enforcement** — Add transaction policies to restrict operations on certain accounts
8. **Solana support** — Extend the manager to handle Solana accounts alongside EVM

### Bonus
9. **Wallet persistence** — Save/restore wallet state across runs
10. **Transaction history** — Track and display all operations performed

## Getting Started

The `starter.py` file provides a `PortfolioManager` class scaffold. Implement the methods and add your own.

## Evaluation Criteria

- Does it run without errors?
- Are CDP SDK methods used correctly?
- Is error handling present for API calls?
- Is the code well-organized and readable?
- Does it demonstrate knowledge from multiple modules?

## Tips

- Use Base Sepolia testnet for all operations
- Request faucet funds before attempting transfers or swaps
- Use `get_or_create_account` for idempotent account creation
- Check `liquidity_available` before executing swaps
- Handle async operations properly with `async with CdpClient()`
