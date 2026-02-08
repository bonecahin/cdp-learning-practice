"""
Exercise: OpenAI Agents SDK Integration
Module: 09 - AgentKit Frameworks
Difficulty: Advanced

Objective:
    Adapt AgentKit tools for use with OpenAI's function calling interface.

Instructions:
    1. Convert AgentKit tools to OpenAI function definitions
    2. Implement a manual tool dispatch loop
    3. Handle the function call -> result -> response cycle

Hints:
    - Convert tools to OpenAI format: {name, description, parameters}
    - Use OpenAI client for chat completions with functions
    - Dispatch tool calls based on function name

Docs:
    https://docs.cdp.coinbase.com/agent-kit/welcome
"""

from dotenv import load_dotenv
from coinbase_agentkit import AgentKit

load_dotenv()


def convert_tools_to_openai_format(tools):
    """Convert AgentKit tools to OpenAI function calling format.

    Args:
        tools: List of AgentKit tool objects.

    Returns:
        List of OpenAI function definitions, or None.
    """
    functions = []
    for tool in tools:
        func_def = {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description,
                "parameters": tool.args_schema.schema() if hasattr(tool, "args_schema") else {},
            },
        }
        functions.append(func_def)
    return functions


def setup_openai_agent():
    """Set up an agent using OpenAI's function calling with AgentKit tools.

    Returns:
        Dict with agent info and available functions, or None.
    """
    try:
        agent_kit = AgentKit()
        tools = agent_kit.get_tools()
        functions = convert_tools_to_openai_format(tools)
        return {
            "tool_count": len(tools),
            "functions": [f["function"]["name"] for f in functions],
        }
    except Exception as e:
        print(f"Error: {e}")
        return None


if __name__ == "__main__":
    result = setup_openai_agent()
    if result:
        print(f"OpenAI agent configured with {result['tool_count']} functions:")
        for name in result['functions']:
            print(f"  - {name}")
    else:
        print("Exercise incomplete - implement setup_openai_agent()")
