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

from dotenv import load_dotenv

load_dotenv()


def create_multi_action_agent():
    """Create an agent with multiple action providers.

    Returns:
        Tuple of (agent, tool_names_list), or None.
    """
    # TODO: Import necessary modules from coinbase_agentkit and langchain
    # TODO: Create wallet provider
    # TODO: Set up multiple action providers
    # TODO: Create AgentKit with all providers
    # TODO: Get LangChain tools
    # TODO: Create agent with ChatOpenAI
    # TODO: Return (agent, [tool.name for tool in tools])
    pass


# --- DO NOT MODIFY BELOW ---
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
