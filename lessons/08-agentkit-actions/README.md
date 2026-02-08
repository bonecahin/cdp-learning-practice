# Module 08: AgentKit Action Providers

## Overview

Action Providers are the capability layer of AgentKit. Each provider is a class that bundles related blockchain operations into discrete, LLM-invocable actions. When you configure an AgentKit instance with action providers, their actions become tools the agent can reason about and call.

This lesson covers the full catalog of built-in action providers, how to compose them for multi-capability agents, and how to build your own custom action providers.

---

## Prerequisites

- Lesson 7 completed (AgentKit fundamentals, wallet providers)
- `pip install coinbase-agentkit`
- A configured wallet provider (any of the providers from Lesson 7)

---

## Action Provider Architecture

An action provider is a class that:

1. **Inherits from `ActionProvider`**, parameterized by the wallet provider type it supports.
2. **Defines actions** using the `@create_action` decorator, which registers them as tools.
3. **Declares network compatibility** via `supports_network()`.

Each action has a `name`, `description` (used by the LLM to decide when to call it), a Pydantic `schema` for argument validation, and an implementation function that receives the wallet provider and validated arguments.

```
ActionProvider
  |-- action_1(wallet_provider, args) -> str
  |-- action_2(wallet_provider, args) -> str
  |-- supports_network(network) -> bool
```

The return type is always `str` -- a human-readable result that feeds back into the LLM's context.

---

## Built-in Action Providers

### Wallet Actions (`WalletActionProvider`)

Registered by default when you create an `AgentKit()` instance.

| Action | Description |
|---|---|
| `get_wallet_details` | Returns the wallet address, network, and provider type. |
| `get_balance` | Returns the native token balance (ETH, SOL, etc.) or a specified asset balance. |
| `native_transfer` | Transfers native tokens to a destination address. |

```python
from coinbase_agentkit import AgentKit

# WalletActionProvider is included by default
agent_kit = AgentKit()
tools = agent_kit.get_tools()
# tools: [get_wallet_details, get_balance, native_transfer]
```

### ERC20 Actions (`Erc20ActionProvider`)

Operations on ERC-20 fungible tokens.

| Action | Description |
|---|---|
| `erc20_get_balance` | Get balance of a specific ERC-20 token by contract address. |
| `erc20_transfer` | Transfer ERC-20 tokens to a recipient. |
| `erc20_approve` | Approve a spender to transfer tokens on your behalf. |
| `erc20_get_allowance` | Check the current allowance for a spender. |

```python
from coinbase_agentkit import AgentKit, AgentKitConfig, erc20_action_provider

agent_kit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
    action_providers=[erc20_action_provider()],
))
```

### ERC721 Actions (`Erc721ActionProvider`)

Operations on ERC-721 non-fungible tokens (NFTs).

| Action | Description |
|---|---|
| `erc721_get_balance` | Get the number of NFTs owned from a specific collection. |
| `erc721_transfer` | Transfer an NFT (by token ID) to a recipient. |
| `erc721_mint` | Mint a new NFT from a contract that supports public minting. |

```python
from coinbase_agentkit import AgentKit, AgentKitConfig, erc721_action_provider

agent_kit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
    action_providers=[erc721_action_provider()],
))
```

### CDP API Actions (`CdpApiActionProvider`)

Actions that call the CDP platform API (not direct on-chain transactions).

| Action | Description |
|---|---|
| `request_faucet_funds` | Request testnet tokens from the CDP faucet. |

```python
from coinbase_agentkit import AgentKit, AgentKitConfig, cdp_api_action_provider

agent_kit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
    action_providers=[
        cdp_api_action_provider(
            api_key_id="CDP_API_KEY_ID",
            api_key_secret="CDP_API_KEY_SECRET",
        ),
    ],
))
```

### Compound Finance Actions (`CompoundActionProvider`)

Interact with Compound V3 lending protocol.

| Action | Description |
|---|---|
| `compound_supply` | Supply an asset to a Compound market to earn interest. |
| `compound_withdraw` | Withdraw a previously supplied asset. |
| `compound_borrow` | Borrow an asset against supplied collateral. |
| `compound_repay` | Repay an outstanding borrow position. |

```python
from coinbase_agentkit import AgentKit, AgentKitConfig, compound_action_provider

agent_kit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
    action_providers=[compound_action_provider()],
))
```

### Pyth Oracle Actions (`PythActionProvider`)

Fetch real-time price data from the Pyth Network oracle.

| Action | Description |
|---|---|
| `pyth_fetch_price` | Fetch the current price of an asset by its Pyth price feed ID. |
| `pyth_fetch_price_feed_id` | Look up the Pyth price feed ID for a given token symbol. |

```python
from coinbase_agentkit import AgentKit, AgentKitConfig, pyth_action_provider

agent_kit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
    action_providers=[pyth_action_provider()],
))
```

### Onramp Actions (`OnrampActionProvider`)

Generate fiat-to-crypto onramp URLs via Coinbase Onramp.

| Action | Description |
|---|---|
| `get_onramp_buy_url` | Generate a URL that lets a user purchase crypto with fiat currency. |

```python
from coinbase_agentkit import AgentKit, AgentKitConfig, onramp_action_provider

agent_kit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
    action_providers=[
        onramp_action_provider(
            app_id="YOUR_CDP_PROJECT_ID",
        ),
    ],
))
```

### x402 HTTP Actions (`X402ActionProvider`)

Make HTTP requests using the x402 payment protocol, where API calls are paid for with crypto micropayments.

| Action | Description |
|---|---|
| `make_http_request` | Make an HTTP request to a URL. If it returns a 402 Payment Required, the agent can pay and retry. |
| `retry_http_request_with_x402` | Retry a failed 402 request by constructing and attaching a payment header. |

```python
from coinbase_agentkit import AgentKit, AgentKitConfig, x402_action_provider

agent_kit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
    action_providers=[x402_action_provider()],
))
```

---

## Composing Multiple Action Providers

The real power of AgentKit emerges when you combine providers. An agent with access to wallet, ERC-20, oracle, and lending actions can autonomously manage a DeFi portfolio.

```python
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpWalletProvider,
    CdpWalletProviderConfig,
    cdp_api_action_provider,
    erc20_action_provider,
    erc721_action_provider,
    compound_action_provider,
    pyth_action_provider,
    wallet_action_provider,
)

wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
    network_id="base-sepolia",
))

agent_kit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
    action_providers=[
        wallet_action_provider(),
        cdp_api_action_provider(
            api_key_id="KEY_ID",
            api_key_secret="KEY_SECRET",
        ),
        erc20_action_provider(),
        erc721_action_provider(),
        compound_action_provider(),
        pyth_action_provider(),
    ],
))

# All actions from all providers are merged into one tool list
tools = agent_kit.get_tools()
print(f"Total tools available: {len(tools)}")
for tool in tools:
    print(f"  {tool.name}")
```

Output:

```
Total tools available: 17
  get_wallet_details
  get_balance
  native_transfer
  request_faucet_funds
  erc20_get_balance
  erc20_transfer
  erc20_approve
  erc20_get_allowance
  erc721_get_balance
  erc721_transfer
  erc721_mint
  compound_supply
  compound_withdraw
  compound_borrow
  compound_repay
  pyth_fetch_price
  pyth_fetch_price_feed_id
```

### Tool Count Considerations

LLMs perform best with a focused tool set. If you give an agent 30+ tools, it may select the wrong one or hallucinate parameters. Guidelines:

- **Narrow agents** (5-8 tools): Best accuracy. Build single-purpose agents (e.g., "token transfer agent", "DeFi lending agent").
- **Broad agents** (10-20 tools): Acceptable with strong system prompts that explain when to use each tool.
- **Over 20 tools**: Consider splitting into multiple specialized agents that coordinate.

---

## Creating Custom Action Providers

When built-in providers do not cover your use case, build your own.

### Step 1: Define the Argument Schema

Use Pydantic `BaseModel` to define the inputs your action expects. The LLM uses the field names and descriptions to construct valid arguments.

```python
from pydantic import BaseModel, Field

class SwapTokensSchema(BaseModel):
    """Schema for swapping tokens on a DEX."""
    from_token: str = Field(description="Contract address of the token to sell")
    to_token: str = Field(description="Contract address of the token to buy")
    amount: str = Field(description="Amount of from_token to swap (in wei)")
    slippage_bps: int = Field(
        default=50,
        description="Maximum slippage in basis points (default 50 = 0.5%)",
    )
```

### Step 2: Implement the Action Provider Class

```python
from coinbase_agentkit import ActionProvider, WalletProvider, create_action
from coinbase_agentkit.network import Network

class DexSwapActionProvider(ActionProvider[WalletProvider]):
    """Action provider for executing token swaps on a DEX."""

    def __init__(self, router_address: str):
        super().__init__("dex-swap", [])
        self.router_address = router_address

    @create_action(
        name="swap_tokens",
        description=(
            "Swap one ERC-20 token for another using a DEX router. "
            "Requires the contract addresses of both tokens and the amount to swap. "
            "The agent's wallet must have sufficient balance and approval set for the router."
        ),
        schema=SwapTokensSchema,
    )
    def swap_tokens(self, wallet_provider: WalletProvider, args: dict) -> str:
        """Execute a token swap."""
        from_token = args["from_token"]
        to_token = args["to_token"]
        amount = args["amount"]
        slippage_bps = args.get("slippage_bps", 50)

        # Build the swap transaction calldata
        # (In production, you would encode the router's swap function here)
        calldata = self._encode_swap(from_token, to_token, amount, slippage_bps)

        try:
            tx_hash = wallet_provider.send_transaction({
                "to": self.router_address,
                "data": calldata,
                "value": "0x0",
            })
            return (
                f"Swap executed successfully.\n"
                f"From: {from_token}\n"
                f"To: {to_token}\n"
                f"Amount: {amount}\n"
                f"Tx hash: {tx_hash}"
            )
        except Exception as e:
            return f"Swap failed: {e}"

    def _encode_swap(self, from_token, to_token, amount, slippage_bps) -> str:
        """Encode swap calldata. Replace with actual ABI encoding."""
        # Placeholder -- use web3.py or eth_abi for real encoding
        return "0x"

    def supports_network(self, network: Network) -> bool:
        """Only support Base networks."""
        return network.chain_id in (8453, 84532)  # Base mainnet & sepolia
```

### Step 3: Register the Custom Provider

```python
from coinbase_agentkit import AgentKit, AgentKitConfig, wallet_action_provider

agent_kit = AgentKit(AgentKitConfig(
    wallet_provider=wallet_provider,
    action_providers=[
        wallet_action_provider(),
        DexSwapActionProvider(router_address="0xDEX_ROUTER_ADDRESS"),
    ],
))
```

### Step 4: Verify Registration

```python
tools = agent_kit.get_tools()
for tool in tools:
    print(f"{tool.name}: {tool.description[:60]}")

# Output:
# get_wallet_details: Returns the wallet address, network, and ...
# get_balance: Returns the native token balance or a specif...
# native_transfer: Transfers native tokens to a destination addr...
# swap_tokens: Swap one ERC-20 token for another using a DEX...
```

---

## Advanced Custom Provider: Read-Only Actions

Some actions do not require a wallet (e.g., fetching prices, reading contract state). Use `ActionProvider[None]` to indicate the action is wallet-independent:

```python
from coinbase_agentkit import ActionProvider, create_action
from coinbase_agentkit.network import Network
from pydantic import BaseModel, Field
import httpx

class FetchTokenInfoSchema(BaseModel):
    contract_address: str = Field(description="ERC-20 contract address")
    chain_id: int = Field(default=8453, description="Chain ID (default: Base mainnet)")

class TokenInfoActionProvider(ActionProvider[None]):
    """Fetch token metadata from a block explorer API."""

    def __init__(self, api_key: str):
        super().__init__("token-info", [])
        self.api_key = api_key

    @create_action(
        name="fetch_token_info",
        description="Fetch metadata (name, symbol, decimals, total supply) for an ERC-20 token.",
        schema=FetchTokenInfoSchema,
    )
    def fetch_token_info(self, _wallet_provider: None, args: dict) -> str:
        address = args["contract_address"]
        chain_id = args.get("chain_id", 8453)
        base_url = "https://api.basescan.org/api" if chain_id == 8453 else "https://api-sepolia.basescan.org/api"

        resp = httpx.get(base_url, params={
            "module": "token",
            "action": "tokeninfo",
            "contractaddress": address,
            "apikey": self.api_key,
        })
        data = resp.json()

        if data.get("status") == "1" and data.get("result"):
            info = data["result"][0]
            return (
                f"Token: {info['name']} ({info['symbol']})\n"
                f"Decimals: {info['decimals']}\n"
                f"Total Supply: {info['totalSupply']}"
            )
        return f"Could not fetch token info for {address}: {data.get('message', 'Unknown error')}"

    def supports_network(self, network: Network) -> bool:
        return network.chain_id in (8453, 84532)
```

---

## Network Compatibility

The `supports_network` method controls which networks an action provider is available on. AgentKit calls this during tool resolution and filters out providers that do not support the wallet's current network.

```python
def supports_network(self, network: Network) -> bool:
    """Return True if this provider supports the given network."""
    # The Network object has:
    #   network.chain_id     -> int (e.g., 8453 for Base mainnet)
    #   network.network_id   -> str (e.g., "base-mainnet")
    #   network.protocol     -> str (e.g., "evm", "solana")

    # Example: EVM-only provider
    return network.protocol == "evm"
```

If `supports_network` returns `False`, none of the provider's actions will appear in the tool list for that agent run.

---

## Action Provider Patterns

### Stateful Providers

Providers can hold state between action invocations -- useful for caching, rate limiting, or tracking multi-step workflows:

```python
class RateLimitedProvider(ActionProvider[WalletProvider]):
    def __init__(self, max_calls_per_minute: int = 10):
        super().__init__("rate-limited", [])
        self._call_timestamps: list[float] = []
        self._max_calls = max_calls_per_minute

    @create_action(name="limited_action", description="...", schema=SomeSchema)
    def limited_action(self, wallet_provider: WalletProvider, args: dict) -> str:
        import time
        now = time.time()
        # Prune old timestamps
        self._call_timestamps = [t for t in self._call_timestamps if now - t < 60]
        if len(self._call_timestamps) >= self._max_calls:
            return "Rate limit exceeded. Try again in a minute."
        self._call_timestamps.append(now)
        # ... perform action ...
        return "Action completed."

    def supports_network(self, network: Network) -> bool:
        return True
```

### Providers with External Dependencies

Inject API clients, database connections, or other dependencies through the constructor:

```python
class AnalyticsActionProvider(ActionProvider[WalletProvider]):
    def __init__(self, db_client, analytics_api_key: str):
        super().__init__("analytics", [])
        self.db = db_client
        self.api_key = analytics_api_key

    @create_action(name="log_transaction", description="...", schema=LogTxSchema)
    def log_transaction(self, wallet_provider: WalletProvider, args: dict) -> str:
        self.db.insert("transactions", {
            "wallet": wallet_provider.get_address(),
            "action": args["action_name"],
            "timestamp": args["timestamp"],
        })
        return "Transaction logged."

    def supports_network(self, network: Network) -> bool:
        return True
```

---

## Complete Example: Multi-Capability Agent

A fully composed agent with wallet management, token operations, price feeds, and faucet access:

```python
import os
from dotenv import load_dotenv
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpWalletProvider,
    CdpWalletProviderConfig,
    wallet_action_provider,
    cdp_api_action_provider,
    erc20_action_provider,
    pyth_action_provider,
)

load_dotenv()

def main():
    wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
        network_id="base-sepolia",
    ))

    agent_kit = AgentKit(AgentKitConfig(
        wallet_provider=wallet_provider,
        action_providers=[
            wallet_action_provider(),
            cdp_api_action_provider(
                api_key_id=os.getenv("CDP_API_KEY_ID"),
                api_key_secret=os.getenv("CDP_API_KEY_SECRET"),
            ),
            erc20_action_provider(),
            pyth_action_provider(),
        ],
    ))

    tools = agent_kit.get_tools()
    tool_map = {tool.name: tool for tool in tools}

    # 1. Check wallet details
    print("=== Wallet Details ===")
    print(tool_map["get_wallet_details"].func())

    # 2. Request testnet funds
    print("\n=== Requesting Faucet Funds ===")
    print(tool_map["request_faucet_funds"].func())

    # 3. Check balance
    print("\n=== Balance ===")
    print(tool_map["get_balance"].func())

    # 4. Fetch ETH price from Pyth
    print("\n=== ETH Price ===")
    feed_id = tool_map["pyth_fetch_price_feed_id"].func(token_symbol="ETH")
    print(f"Feed ID: {feed_id}")
    price = tool_map["pyth_fetch_price"].func(price_feed_id=feed_id)
    print(f"Price: {price}")

if __name__ == "__main__":
    main()
```

---

## Exercises

| # | Exercise | File (Python) | File (TypeScript) |
|---|----------|---------------|-------------------|
| 1 | Built-in Actions | `exercises/python/08-agentkit-actions/ex01_builtin_actions.py` | `exercises/typescript/08-agentkit-actions/ex01-builtin-actions.ts` |
| 2 | Custom Action Provider | `exercises/python/08-agentkit-actions/ex02_custom_action_provider.py` | `exercises/typescript/08-agentkit-actions/ex02-custom-action-provider.ts` |
| 3 | Multi-Action Agent | `exercises/python/08-agentkit-actions/ex03_multi_action_agent.py` | `exercises/typescript/08-agentkit-actions/ex03-multi-action-agent.ts` |

---

## Key Takeaways

1. **Action providers are composable** -- mix and match built-in providers to assemble the exact capability set your agent needs.
2. **Each action is self-describing** -- the name, description, and Pydantic schema give the LLM everything it needs to invoke the action correctly.
3. **Custom providers are first-class** -- the same `ActionProvider` base class and `@create_action` decorator used internally are available for your own actions.
4. **Network filtering is automatic** -- `supports_network()` ensures actions only appear when relevant to the wallet's current chain.
5. **Keep tool sets focused** -- fewer, well-described tools yield better LLM accuracy than a sprawling toolkit.

---

## Next Steps

- **Lesson 9**: Connect these action providers to LLM frameworks (LangChain, OpenAI Agents SDK) to build autonomous conversational agents.
