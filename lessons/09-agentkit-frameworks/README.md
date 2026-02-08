# Module 09: AgentKit Framework Integrations

## Overview

AgentKit provides the blockchain capabilities. Framework integrations connect those capabilities to LLM reasoning engines that decide _when_ and _how_ to use them. This lesson covers the two primary integration paths -- **LangChain/LangGraph** and the **OpenAI Agents SDK** -- along with production patterns for building safe, conversational blockchain agents.

---

## Prerequisites

- Lessons 7-8 completed (AgentKit fundamentals, action providers)
- An `OPENAI_API_KEY` environment variable set
- Install the framework packages:

```bash
# LangChain integration
pip install coinbase-agentkit-langchain langchain-openai langgraph

# Core AgentKit (if not already installed)
pip install coinbase-agentkit
```

---

## Framework Integration Architecture

All framework integrations follow the same pattern:

```
AgentKit (wallet + action providers)
    |
    v
Framework Adapter (converts AgentKit tools -> framework-native tools)
    |
    v
LLM Agent (reasoning loop: observe -> think -> act -> observe)
    |
    v
User Interface (CLI, API, chat UI)
```

The adapter layer is thin. It transforms each AgentKit tool (with its name, description, schema, and function) into the tool format that the target framework expects. The agent's reasoning loop, memory, and orchestration are handled entirely by the framework.

---

## LangChain / LangGraph Integration

LangGraph is LangChain's agent orchestration layer. It provides `create_react_agent`, which builds a ReAct (Reason + Act) agent that can call tools in a loop until it has enough information to respond.

### Basic Setup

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
from coinbase_agentkit_langchain import get_langchain_tools
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

load_dotenv()

# 1. Configure AgentKit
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

# 2. Convert AgentKit tools to LangChain tools
tools = get_langchain_tools(agent_kit)

# 3. Create the LLM and agent
llm = ChatOpenAI(model="gpt-4o")
agent = create_react_agent(llm=llm, tools=tools)

# 4. Run a single query
result = agent.invoke({
    "messages": [("user", "What is my wallet address and ETH balance?")]
})

# Extract the final response
final_message = result["messages"][-1]
print(final_message.content)
```

### What `get_langchain_tools` Returns

`get_langchain_tools(agent_kit)` returns a list of `langchain_core.tools.StructuredTool` objects. Each has:

- `name`: The action name (e.g., `"get_wallet_details"`)
- `description`: The action description (used in the LLM's system prompt)
- `args_schema`: A Pydantic model defining the expected arguments
- `func`: The callable that executes the action

These are standard LangChain tools -- you can mix them with any other LangChain tools (web search, file I/O, custom functions).

---

## Building a Conversational Agent

A single `invoke` call is useful for one-shot queries. For interactive sessions, build a conversation loop that maintains message history.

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
from coinbase_agentkit_langchain import get_langchain_tools
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage

load_dotenv()

SYSTEM_PROMPT = """You are a blockchain assistant powered by Coinbase AgentKit.
You can check wallet balances, transfer tokens, fetch prices, and interact with DeFi protocols.

Rules:
- Always confirm the action you are about to take before executing transfers.
- Display transaction hashes after successful operations.
- If you are unsure about a request, ask for clarification.
- Never transfer tokens without explicit user approval.
"""

def build_agent():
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

    tools = get_langchain_tools(agent_kit)
    llm = ChatOpenAI(model="gpt-4o")

    # MemorySaver persists conversation state across turns
    memory = MemorySaver()

    agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=SYSTEM_PROMPT,
        checkpointer=memory,
    )
    return agent

def run_conversation():
    agent = build_agent()

    # Thread ID groups messages into a single conversation
    config = {"configurable": {"thread_id": "user-session-1"}}

    print("Blockchain Agent (type 'quit' to exit)")
    print("-" * 40)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ("quit", "exit", "q"):
            break
        if not user_input:
            continue

        result = agent.invoke(
            {"messages": [HumanMessage(content=user_input)]},
            config=config,
        )

        response = result["messages"][-1].content
        print(f"\nAgent: {response}")

if __name__ == "__main__":
    run_conversation()
```

### Conversation Flow Example

```
You: What is my wallet address?
Agent: Your wallet address is 0xaB3c...7F2d on the Base Sepolia testnet.

You: Request some testnet ETH from the faucet
Agent: I've requested testnet ETH from the faucet. The transaction hash is 0x1234...abcd.
It may take a few seconds for the funds to appear.

You: Now check my balance
Agent: Your current balance is 0.1 ETH on Base Sepolia.

You: What is the current price of ETH?
Agent: The current price of ETH is $3,245.67 (via Pyth Network oracle).
```

---

## Streaming Responses

For real-time output (useful in web UIs), use `astream_events`:

```python
import asyncio
from langchain_core.messages import HumanMessage

async def stream_agent_response(agent, user_input: str, config: dict):
    """Stream the agent's response token by token."""
    async for event in agent.astream_events(
        {"messages": [HumanMessage(content=user_input)]},
        config=config,
        version="v2",
    ):
        kind = event["event"]

        # Stream LLM tokens as they arrive
        if kind == "on_chat_model_stream":
            token = event["data"]["chunk"].content
            if token:
                print(token, end="", flush=True)

        # Log tool invocations
        elif kind == "on_tool_start":
            tool_name = event["name"]
            print(f"\n[Calling tool: {tool_name}]")

        elif kind == "on_tool_end":
            print(f"[Tool result: {event['data'].output[:100]}]")

    print()  # Newline after streaming completes

async def main():
    agent = build_agent()
    config = {"configurable": {"thread_id": "stream-session"}}
    await stream_agent_response(agent, "Check my wallet balance", config)

asyncio.run(main())
```

---

## OpenAI Agents SDK Integration

The OpenAI Agents SDK uses function calling to let the model invoke tools. AgentKit tools can be adapted to this pattern.

### Adapter Pattern

```python
import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpWalletProvider,
    CdpWalletProviderConfig,
    wallet_action_provider,
    cdp_api_action_provider,
)

load_dotenv()

# 1. Build AgentKit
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
    ],
))

# 2. Convert AgentKit tools to OpenAI function definitions
agentkit_tools = agent_kit.get_tools()
tool_map = {tool.name: tool for tool in agentkit_tools}

openai_functions = []
for tool in agentkit_tools:
    schema = tool.args_schema.model_json_schema() if tool.args_schema else {"type": "object", "properties": {}}
    openai_functions.append({
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description,
            "parameters": schema,
        },
    })

# 3. Run the agent loop
client = OpenAI()
messages = [
    {"role": "system", "content": "You are a blockchain assistant. Use the provided tools to help users."},
    {"role": "user", "content": "What is my wallet address and balance?"},
]

while True:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        tools=openai_functions,
    )

    choice = response.choices[0]

    # If the model wants to call tools
    if choice.finish_reason == "tool_calls":
        assistant_message = choice.message
        messages.append(assistant_message)

        for tool_call in assistant_message.tool_calls:
            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments)

            # Execute via AgentKit
            tool = tool_map[func_name]
            result = tool.func(**func_args) if func_args else tool.func()

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result),
            })
    else:
        # Final response
        print(choice.message.content)
        break
```

This pattern works with any OpenAI-compatible API (including local models served via vLLM or Ollama with function calling support).

---

## Agent Design Patterns

### Single-Turn vs. Conversational

| Pattern | Use Case | Implementation |
|---|---|---|
| **Single-turn** | One question, one answer. Stateless. | `agent.invoke({"messages": [("user", query)]})` |
| **Conversational** | Multi-turn dialogue with memory. | Use `MemorySaver` checkpointer + thread IDs. |
| **Autonomous** | Agent runs continuously, monitoring conditions. | Loop with `time.sleep()` + conditional tool invocation. |

### Autonomous Monitoring Agent

```python
import time
from langchain_core.messages import HumanMessage

def run_monitoring_agent(agent, config, check_interval_seconds=300):
    """Agent that monitors ETH price and alerts on significant changes."""
    last_price = None

    while True:
        result = agent.invoke(
            {"messages": [HumanMessage(content=(
                "Fetch the current ETH price. "
                f"The last known price was {last_price or 'unknown'}. "
                "If the price changed by more than 2%, report it as an alert. "
                "Otherwise, just confirm the current price."
            ))]},
            config=config,
        )

        response = result["messages"][-1].content
        print(f"[{time.strftime('%H:%M:%S')}] {response}")

        # Extract price for next iteration (simplified)
        # In production, parse the structured output
        last_price = response

        time.sleep(check_interval_seconds)
```

### Error Recovery

LLM agents sometimes call tools with invalid arguments or encounter on-chain failures. Build resilience into your system prompt and agent configuration.

**System prompt strategies:**

```python
RESILIENT_SYSTEM_PROMPT = """You are a blockchain assistant.

Error handling rules:
1. If a tool call fails, read the error message carefully.
2. If it is a parameter error, fix the parameters and retry once.
3. If it is an insufficient balance error, inform the user and suggest requesting faucet funds.
4. If it is a network error, wait a moment and retry once.
5. Never retry more than once. If the second attempt fails, report the error to the user.
6. Never guess at contract addresses. Ask the user if you do not have one.
"""
```

**Programmatic retry with LangGraph:**

```python
from langgraph.prebuilt import create_react_agent

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=RESILIENT_SYSTEM_PROMPT,
    # Maximum number of tool invocation steps before forcing a response
    recursion_limit=15,
)
```

---

## Safety Best Practices

AI agents with blockchain access can move real value. Safety is not optional.

### 1. Transaction Confirmation

Never let the agent auto-execute high-value transfers. Use a confirmation pattern:

```python
SAFE_SYSTEM_PROMPT = """You are a blockchain assistant.

CRITICAL SAFETY RULES:
- Before executing ANY transfer (native or ERC-20), you MUST:
  1. State the exact amount, token, and destination address.
  2. Ask the user to confirm with "yes" before proceeding.
  3. Only execute the transfer after receiving explicit confirmation.
- Never transfer more than 0.1 ETH in a single transaction without additional confirmation.
- Never interact with unverified smart contracts.
"""
```

### 2. Allowlisted Addresses

Restrict transfers to known addresses:

```python
from coinbase_agentkit import ActionProvider, WalletProvider, create_action
from coinbase_agentkit.network import Network
from pydantic import BaseModel, Field

class SafeTransferSchema(BaseModel):
    to_address: str = Field(description="Destination address")
    amount: str = Field(description="Amount to transfer in ETH")

class SafeTransferProvider(ActionProvider[WalletProvider]):
    """Transfer provider that only allows sends to allowlisted addresses."""

    def __init__(self, allowed_addresses: list[str]):
        super().__init__("safe-transfer", [])
        self.allowed = {addr.lower() for addr in allowed_addresses}

    @create_action(
        name="safe_native_transfer",
        description="Transfer ETH to an allowlisted address.",
        schema=SafeTransferSchema,
    )
    def safe_transfer(self, wallet_provider: WalletProvider, args: dict) -> str:
        to = args["to_address"].lower()
        if to not in self.allowed:
            return f"BLOCKED: Address {to} is not in the allowlist. Transfer denied."

        from web3 import Web3
        amount_wei = Web3.to_wei(args["amount"], "ether")
        tx_hash = wallet_provider.send_transaction({
            "to": to,
            "value": hex(amount_wei),
        })
        return f"Transfer of {args['amount']} ETH to {to} successful. Tx: {tx_hash}"

    def supports_network(self, network: Network) -> bool:
        return network.protocol == "evm"
```

### 3. Spending Limits

Implement per-session or per-day spending caps:

```python
from decimal import Decimal

class SpendingTracker:
    def __init__(self, max_per_session: Decimal):
        self.max_per_session = max_per_session
        self.spent = Decimal("0")

    def request_spend(self, amount: Decimal) -> bool:
        if self.spent + amount > self.max_per_session:
            return False
        self.spent += amount
        return True

    @property
    def remaining(self) -> Decimal:
        return self.max_per_session - self.spent
```

### 4. Testnet-First Development

Always develop and test on `base-sepolia` before deploying to `base-mainnet`. Use the faucet action provider to fund test wallets:

```python
# Development configuration
wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
    network_id="base-sepolia",  # ALWAYS testnet during development
))
```

### 5. Audit Logging

Log every tool invocation for post-hoc review:

```python
import json
import logging
from datetime import datetime, timezone

logger = logging.getLogger("agentkit.audit")
logger.setLevel(logging.INFO)
handler = logging.FileHandler("agent_audit.log")
handler.setFormatter(logging.Formatter("%(message)s"))
logger.addHandler(handler)

def audit_wrap(tool):
    """Wrap a tool function with audit logging."""
    original_func = tool.func

    def wrapped(*args, **kwargs):
        start = datetime.now(timezone.utc)
        try:
            result = original_func(*args, **kwargs)
            logger.info(json.dumps({
                "timestamp": start.isoformat(),
                "tool": tool.name,
                "args": str(kwargs),
                "result": str(result)[:500],
                "status": "success",
            }))
            return result
        except Exception as e:
            logger.info(json.dumps({
                "timestamp": start.isoformat(),
                "tool": tool.name,
                "args": str(kwargs),
                "error": str(e),
                "status": "failure",
            }))
            raise

    tool.func = wrapped
    return tool

# Apply audit wrapping to all tools
tools = [audit_wrap(tool) for tool in get_langchain_tools(agent_kit)]
```

---

## Complete Example: Production-Ready Conversational Agent

Combining all patterns into a deployable agent:

```python
import os
import json
import logging
from datetime import datetime, timezone
from decimal import Decimal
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
from coinbase_agentkit_langchain import get_langchain_tools
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logger = logging.getLogger("agent")

SYSTEM_PROMPT = """You are a blockchain operations assistant powered by Coinbase AgentKit.
You operate on the Base Sepolia testnet.

Capabilities:
- Check wallet details and balances
- Transfer ETH and ERC-20 tokens
- Fetch real-time token prices via Pyth oracles
- Request testnet funds from the faucet

Safety rules:
- Before any transfer, state the amount, token, and destination, then ask for confirmation.
- If a tool call fails, explain the error and suggest a fix.
- Never guess contract addresses -- ask the user.
- Always display transaction hashes after successful operations.
"""

def create_agent():
    """Build and return the agent with full configuration."""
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

    tools = get_langchain_tools(agent_kit)
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    memory = MemorySaver()

    agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=SYSTEM_PROMPT,
        checkpointer=memory,
    )

    # Export wallet data for persistence
    wallet_data = wallet_provider.export_wallet()
    logger.info(f"Agent wallet: {wallet_provider.get_address()}")

    return agent, wallet_data

def main():
    agent, wallet_data = create_agent()
    config = {"configurable": {"thread_id": "main-session"}}

    print("CDP Blockchain Agent")
    print("=" * 40)
    print("Type your request. Commands: 'quit' to exit, 'tools' to list available tools.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            break
        if user_input.lower() == "tools":
            # List available tools by inspecting the agent
            result = agent.invoke(
                {"messages": [HumanMessage(content="List all the tools you have access to, with a one-line description of each.")]},
                config=config,
            )
            print(f"\nAgent: {result['messages'][-1].content}\n")
            continue

        # Invoke agent
        try:
            result = agent.invoke(
                {"messages": [HumanMessage(content=user_input)]},
                config=config,
            )
            response = result["messages"][-1].content
            print(f"\nAgent: {response}\n")
        except Exception as e:
            logger.error(f"Agent error: {e}")
            print(f"\nError: {e}\n")

if __name__ == "__main__":
    main()
```

---

## Framework Comparison

| Feature | LangChain / LangGraph | OpenAI Agents SDK |
|---|---|---|
| **Tool format** | `StructuredTool` (native adapter) | OpenAI function calling (manual adapter) |
| **Memory** | Built-in via `MemorySaver`, database backends | Manual message list management |
| **Streaming** | `astream_events` with rich event types | OpenAI streaming API |
| **Multi-agent** | LangGraph state machines, supervisor patterns | OpenAI handoff / swarm patterns |
| **LLM flexibility** | Any LangChain-compatible model | OpenAI models (or compatible APIs) |
| **Complexity** | Higher (more abstractions) | Lower (closer to raw API) |
| **CDP support** | First-party `coinbase-agentkit-langchain` package | Manual adapter (shown above) |

**Recommendation**: Use LangChain/LangGraph if you want the fastest path to a working agent with built-in memory, streaming, and multi-model support. Use the OpenAI SDK pattern if you want minimal dependencies and full control over the agent loop.

---

## Exercises

| # | Exercise | File (Python) | File (TypeScript) |
|---|----------|---------------|-------------------|
| 1 | LangChain Agent | `exercises/python/09-agentkit-frameworks/ex01_langchain_agent.py` | `exercises/typescript/09-agentkit-frameworks/ex01-langchain-agent.ts` |
| 2 | OpenAI Agents SDK | `exercises/python/09-agentkit-frameworks/ex02_openai_agents_sdk.py` | `exercises/typescript/09-agentkit-frameworks/ex02-openai-agents-sdk.ts` |

---

## Key Takeaways

1. **`get_langchain_tools(agent_kit)`** is the bridge between AgentKit and LangChain -- it returns standard `StructuredTool` objects that work with any LangChain agent.
2. **Conversational agents** need a checkpointer (`MemorySaver`) and thread IDs to maintain state across turns.
3. **The OpenAI adapter pattern** converts AgentKit tools to OpenAI function definitions and dispatches calls manually -- useful when you want a minimal dependency footprint.
4. **Safety is layered**: system prompts for behavioral rules, custom action providers for programmatic enforcement, audit logging for accountability.
5. **Start on testnet**, validate your agent's behavior thoroughly, and add spending limits and address allowlists before touching mainnet.

---

## Next Steps

With Lessons 7-9 complete, you have the full toolkit for building AI-powered blockchain agents:

- **Lesson 7**: AgentKit architecture, wallet providers, initialization.
- **Lesson 8**: Action providers -- built-in, composed, and custom.
- **Lesson 9**: Framework integrations, conversational agents, safety patterns.

From here, explore:
- Multi-agent architectures (supervisor + specialist agents for complex DeFi strategies).
- Persistent storage backends for conversation history (PostgreSQL, Redis).
- Deploying agents as API services behind FastAPI or similar frameworks.
- Integrating with Coinbase Commerce for agent-powered payment flows.

Proceed to [Module 10: Payments and Onramp](../10-payments-and-onramp/README.md) to learn about fiat-to-crypto onramp integration and the x402 payment protocol.
