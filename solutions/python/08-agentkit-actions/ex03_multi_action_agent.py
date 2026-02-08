"""
Exercise: Multi-Action Agent
Module: 08 - AgentKit Actions
Difficulty: Advanced

Objective:
    Build an agent with multiple action providers that can perform diverse tasks.

Instructions:
    1. Combine wallet, CDP API, and Pyth action providers
    2. Create a LangChain agent with all tools
    3. Test the agent with queries that require different providers

Hints:
    - Combine providers: action_providers=[wallet_provider, cdp_api_provider, pyth_provider]
    - Use get_langchain_tools to convert for LangChain
    - Test with: "What is my balance?", "What is the price of ETH?"

Docs:
    https://docs.cdp.coinbase.com/agent-kit/welcome
"""

import os
from dotenv import load_dotenv
from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpWalletProvider,
    CdpWalletProviderConfig,
    cdp_api_action_provider,
    pyth_action_provider,
)
from coinbase_agentkit_langchain import get_langchain_tools
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI

load_dotenv()


def create_multi_action_agent():
    """Create an agent with multiple action providers.

    Returns:
        Tuple of (agent, tool_names_list), or None.
    """
    try:
        wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
            network_id="base-sepolia",
        ))

        agent_kit = AgentKit(AgentKitConfig(
            wallet_provider=wallet_provider,
            action_providers=[
                cdp_api_action_provider(
                    api_key_id=os.environ["CDP_API_KEY_ID"],
                    api_key_secret=os.environ["CDP_API_KEY_SECRET"],
                ),
                pyth_action_provider(),
            ],
        ))

        tools = get_langchain_tools(agent_kit)
        llm = ChatOpenAI(model="gpt-4o-mini")
        agent = create_react_agent(llm=llm, tools=tools)

        return (agent, [tool.name for tool in tools])
    except Exception as e:
        print(f"Error: {e}")
        return None


if __name__ == "__main__":
    result = create_multi_action_agent()
    if result:
        agent, tools = result
        print(f"Multi-action agent created with {len(tools)} tools:")
        for name in tools:
            print(f"  - {name}")
    else:
        print("Exercise incomplete - implement create_multi_action_agent()")
        print("Note: Requires OPENAI_API_KEY environment variable")
