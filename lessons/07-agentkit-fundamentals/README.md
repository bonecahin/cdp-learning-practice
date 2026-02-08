# Module 07: AgentKit Fundamentals

## Overview

AgentKit is Coinbase's framework for building AI agents that can autonomously interact with blockchains. It provides a structured abstraction layer that connects large language models (LLMs) to on-chain operations -- wallets, transfers, token swaps, staking, and arbitrary smart contract calls -- through a composable provider architecture.

Unlike raw SDK usage where you write imperative code to execute transactions, AgentKit exposes blockchain capabilities as **tools** that an LLM can reason about and invoke through natural language. The agent decides _which_ action to take, constructs the parameters, and executes it -- all within a runtime loop you control.

---

## Prerequisites

- Python 3.10+
- A CDP API key (from [Coinbase Developer Platform](https://portal.cdp.coinbase.com/))
- An `OPENAI_API_KEY` environment variable (required for LLM-powered agents using OpenAI models)
- Familiarity with the CDP SDK fundamentals from Lessons 1-6

---

## Installation

```bash
pip install coinbase-agentkit
```

For framework-specific integrations (covered in Lesson 9):

```bash
pip install coinbase-agentkit-langchain langchain-openai langgraph
```

---

## Core Architecture

AgentKit is built on three primitives:

| Concept | Role |
|---|---|
| **Wallet Provider** | Manages keys, signs transactions, and broadcasts them to a network. |
| **Action Provider** | Defines a set of discrete actions (tools) the agent can invoke. |
| **AgentKit Instance** | Composes wallet and action providers into a unified interface that framework adapters consume. |

The separation is deliberate. Wallet providers handle _how_ you interact with the chain (key management, signing, network selection). Action providers handle _what_ you can do (transfer tokens, fetch prices, mint NFTs). AgentKit binds them together and exposes the result as a list of callable tools.

---

## Basic Initialization

The simplest way to create an AgentKit instance uses sensible defaults:

```python
from coinbase_agentkit import AgentKit

agent_kit = AgentKit()
```

This default configuration:
- Creates a `CdpWalletProvider` using credentials from the `CDP_API_KEY_ID` and `CDP_API_KEY_SECRET` environment variables.
- Registers the `WalletActionProvider`, which exposes `get_wallet_details`, `get_balance`, and `native_transfer`.
- Targets the `base-sepolia` testnet.

The returned `agent_kit` object holds a `.get_tools()` method (or framework-specific adapters) that yields the list of actions the agent can call.

---

## Explicit Configuration

For production use, configure every component explicitly:

```python
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpWalletProvider,
    CdpWalletProviderConfig,
)

# 1. Configure the wallet provider
wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
    api_key_id="CDP API KEY NAME",
    api_key_secret="CDP API KEY SECRET",
    network_id="base-mainnet",
))

# 2. Build the AgentKit instance
agent_kit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
))
```

### Configuration Parameters

`CdpWalletProviderConfig` accepts:

| Parameter | Type | Description |
|---|---|---|
| `api_key_id` | `str` | CDP API key name. Falls back to `CDP_API_KEY_ID` env var. |
| `api_key_secret` | `str` | CDP API key secret. Falls back to `CDP_API_KEY_SECRET` env var. |
| `network_id` | `str` | Target network: `base-mainnet`, `base-sepolia`, `ethereum-mainnet`, `solana-mainnet`, etc. |
| `wallet_data` | `str` | Optional. Serialized wallet state for restoring a previously created wallet. |

`AgentKitConfig` accepts:

| Parameter | Type | Description |
|---|---|---|
| `wallet_provider` | `WalletProvider` | The wallet provider instance to use. |
| `action_providers` | `list` | Optional list of action provider instances. Defaults to `[WalletActionProvider()]`. |

---

## Wallet Providers

AgentKit ships with several wallet providers, each targeting different key management models and chains.

### CdpWalletProvider

The general-purpose provider. Uses CDP's server-side key management to create and manage wallets. Supports EVM networks.

```python
from coinbase_agentkit import CdpWalletProvider, CdpWalletProviderConfig

wallet = CdpWalletProvider(CdpWalletProviderConfig(
    api_key_id="KEY_ID",
    api_key_secret="KEY_SECRET",
    network_id="base-sepolia",
))

# Access wallet details
print(wallet.get_address())
print(wallet.get_network())
```

### CdpEvmWalletProvider

An EVM-specific provider that uses a `wallet_secret` for deterministic key derivation. Useful when you want full control over the wallet seed while still using CDP infrastructure.

```python
from coinbase_agentkit import CdpEvmWalletProvider, CdpEvmWalletProviderConfig

wallet = CdpEvmWalletProvider(CdpEvmWalletProviderConfig(
    api_key_id="KEY_ID",
    api_key_secret="KEY_SECRET",
    wallet_secret="WALLET_SECRET",
    network_id="base-mainnet",
))
```

The `wallet_secret` is a client-side secret used to derive keys. CDP never sees your private keys -- only the encrypted form. This provider is the recommended choice for production EVM agents.

### CdpSmartWalletProvider

Wraps a smart contract wallet (ERC-4337 account abstraction). Enables gasless transactions via paymasters and batched operations.

```python
from coinbase_agentkit import CdpSmartWalletProvider, CdpSmartWalletProviderConfig

wallet = CdpSmartWalletProvider(CdpSmartWalletProviderConfig(
    api_key_id="KEY_ID",
    api_key_secret="KEY_SECRET",
    network_id="base-mainnet",
))
```

### CdpSolanaWalletProvider

For Solana-based agents. Uses CDP key management but targets Solana networks.

```python
from coinbase_agentkit import CdpSolanaWalletProvider, CdpSolanaWalletProviderConfig

wallet = CdpSolanaWalletProvider(CdpSolanaWalletProviderConfig(
    api_key_id="KEY_ID",
    api_key_secret="KEY_SECRET",
    network_id="solana-mainnet",
))
```

### EthAccountWalletProvider

Wraps a local `eth_account.Account` object. No CDP dependency -- useful for testing or when you manage keys yourself.

```python
from eth_account import Account
from coinbase_agentkit import EthAccountWalletProvider, EthAccountWalletProviderConfig

account = Account.from_key("0xYOUR_PRIVATE_KEY")

wallet = EthAccountWalletProvider(EthAccountWalletProviderConfig(
    account=account,
    chain_id=8453,  # Base mainnet
    rpc_url="https://mainnet.base.org",
))
```

### Choosing a Wallet Provider

| Provider | Chain | Key Management | Best For |
|---|---|---|---|
| `CdpWalletProvider` | EVM | CDP server-side | Quick prototyping, testnet |
| `CdpEvmWalletProvider` | EVM | CDP + client secret | Production EVM agents |
| `CdpSmartWalletProvider` | EVM | Smart wallet (4337) | Gasless / batched UX |
| `CdpSolanaWalletProvider` | Solana | CDP server-side | Solana agents |
| `EthAccountWalletProvider` | EVM | Local private key | Testing, self-custody |

---

## Wallet Persistence

Agents often need to survive restarts without creating a new wallet each time. `CdpWalletProvider` supports serialization:

```python
# Export wallet state after creation
wallet_data = wallet.export_wallet()

# Later, restore it
wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
    api_key_id="KEY_ID",
    api_key_secret="KEY_SECRET",
    network_id="base-sepolia",
    wallet_data=wallet_data,
))
```

Store `wallet_data` securely -- it contains the information needed to reconstruct the wallet.

---

## The Agent Runtime Loop

At its core, an AgentKit-powered agent follows this loop:

```
User Input
    |
    v
LLM Reasoning (select tool + arguments)
    |
    v
AgentKit Tool Execution (wallet provider signs & broadcasts)
    |
    v
Result returned to LLM
    |
    v
LLM generates response (or selects next tool)
    |
    v
Output to User
```

A minimal runtime loop without a framework looks like this:

```python
from coinbase_agentkit import AgentKit

agent_kit = AgentKit()
tools = agent_kit.get_tools()

# Each tool has: name, description, args_schema, func
for tool in tools:
    print(f"{tool.name}: {tool.description}")

# Manual invocation (bypassing the LLM for demonstration)
for tool in tools:
    if tool.name == "get_wallet_details":
        result = tool.func()
        print(result)
        break
```

In practice, you pass these tools to a framework like LangChain or the OpenAI Agents SDK, which handles the LLM-tool invocation cycle automatically (see Lesson 9).

---

## Environment Variables

AgentKit reads these environment variables as defaults:

| Variable | Purpose |
|---|---|
| `CDP_API_KEY_ID` | CDP API key name |
| `CDP_API_KEY_SECRET` | CDP API key secret |
| `OPENAI_API_KEY` | OpenAI API key (for LLM-powered agents) |
| `NETWORK_ID` | Default network (e.g., `base-sepolia`) |

You can set them in a `.env` file and load with `python-dotenv`:

```python
from dotenv import load_dotenv
load_dotenv()

# AgentKit will pick up CDP_API_KEY_ID and CDP_API_KEY_SECRET automatically
agent_kit = AgentKit()
```

---

## Complete Example: Wallet Inspection Agent

Putting it all together -- a minimal agent that creates a wallet, inspects it, and prints the results:

```python
import os
from dotenv import load_dotenv
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpWalletProvider,
    CdpWalletProviderConfig,
)

load_dotenv()

def main():
    # Configure wallet provider
    wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
        api_key_id=os.getenv("CDP_API_KEY_ID"),
        api_key_secret=os.getenv("CDP_API_KEY_SECRET"),
        network_id="base-sepolia",
    ))

    # Initialize AgentKit
    agent_kit = AgentKit(AgentKitConfig(
        wallet_provider=wallet_provider,
    ))

    # List available tools
    tools = agent_kit.get_tools()
    print(f"Available tools ({len(tools)}):")
    for tool in tools:
        print(f"  - {tool.name}: {tool.description[:80]}")

    # Invoke a tool directly
    wallet_details = next(t for t in tools if t.name == "get_wallet_details")
    print(f"\nWallet details:\n{wallet_details.func()}")

    # Persist wallet for future runs
    wallet_data = wallet_provider.export_wallet()
    print(f"\nWallet data (store securely): {wallet_data[:80]}...")

if __name__ == "__main__":
    main()
```

---

## Exercises

| # | File | Objective |
|---|------|-----------|
| 1 | `ex01_agentkit_setup.py` / `ex01-agentkit-setup.ts` | Initialize AgentKit with a CDP wallet provider and list available tools |
| 2 | `ex02_wallet_providers.py` / `ex02-wallet-providers.ts` | Configure different wallet provider types and compare capabilities |
| 3 | `ex03_basic_agent.py` / `ex03-basic-agent.ts` | Build a basic agent runtime loop that processes tool calls |

---

## Key Takeaways

1. **AgentKit bridges LLMs and blockchains** by exposing on-chain operations as callable tools.
2. **Wallet Providers** handle key management and signing -- choose the right one for your chain and security model.
3. **Action Providers** define what the agent can do -- they are composable and extensible (see Lesson 8).
4. **The runtime loop** is LLM-driven: the model selects tools, AgentKit executes them, and results feed back into the conversation.
5. **Configuration can be implicit** (env vars) or **explicit** (config objects) -- use explicit configuration in production.

---

## Next Steps

- **Lesson 8**: Deep dive into Action Providers -- built-in capabilities, custom actions, and composing multi-capability agents.
- **Lesson 9**: Framework integrations -- connecting AgentKit to LangChain, OpenAI Agents SDK, and building production-grade conversational agents.
