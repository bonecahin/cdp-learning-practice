"""
Exercise 01: LangChain Agent
Module: 09 - AgentKit Frameworks

Objective:
    Build a conversational AI agent using AgentKit + LangChain + LangGraph.
    The agent can interact with blockchain through natural language.

Prerequisites:
    - OPENAI_API_KEY set in your .env file

Run:
    python exercises/python/09-agentkit-frameworks/ex01_langchain_agent.py
"""

from dotenv import load_dotenv
from coinbase_agentkit import AgentKit, AgentKitConfig, CdpWalletProvider, CdpWalletProviderConfig
from coinbase_agentkit_langchain import get_langchain_tools
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

load_dotenv()


def build_langchain_agent():
    """Build a LangChain-powered blockchain agent.

    Returns:
        The agent executor, ready for conversational use.
    """
    try:
        wallet_provider = CdpWalletProvider(CdpWalletProviderConfig(
            network_id="base-sepolia",
        ))
        agent_kit = AgentKit(AgentKitConfig(wallet_provider=wallet_provider))
        tools = get_langchain_tools(agent_kit)
        llm = ChatOpenAI(model="gpt-4o-mini")
        agent = create_react_agent(llm, tools)
        return agent
    except Exception as e:
        print(f"Error: {e}")
        return None


def chat_with_agent(agent, message: str) -> str:
    """Send a message to the agent and get a response.

    Args:
        agent: The LangGraph agent executor.
        message: User message to send.

    Returns:
        The agent's response text.
    """
    try:
        result = agent.invoke({"messages": [("user", message)]})
        return result["messages"][-1].content
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    agent = build_langchain_agent()
    if agent:
        print("Agent ready! Sending test message...")
        response = chat_with_agent(agent, "What is my wallet address and ETH balance?")
        if response:
            print(f"\nAgent response:\n{response}")
        else:
            print("chat_with_agent() not implemented")
    else:
        print("Exercise incomplete - implement build_langchain_agent()")
