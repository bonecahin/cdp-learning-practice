"""Tests for Module 08: AgentKit Actions - Exercise 03: Multi-Action Agent.

Tests create_multi_action_agent() with mocked external dependencies.
"""

from unittest.mock import MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex03_multi_action_agent_solution",
        "solutions/python/08-agentkit-actions/ex03_multi_action_agent.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestCreateMultiActionAgent:
    """Tests for create_multi_action_agent()."""

    def test_returns_tuple_when_deps_available(self):
        """create_multi_action_agent should return (agent, tool_names)."""
        mock_wallet = MagicMock()
        mock_agent_kit = MagicMock()

        mock_tool1 = MagicMock()
        mock_tool1.name = "get_balance"
        mock_tool2 = MagicMock()
        mock_tool2.name = "fetch_price"
        mock_tools = [mock_tool1, mock_tool2]

        mock_agent = MagicMock()
        mock_env = {"CDP_API_KEY_ID": "test-key", "CDP_API_KEY_SECRET": "test-secret"}

        with patch("coinbase_agentkit.CdpWalletProvider", return_value=mock_wallet), \
             patch("coinbase_agentkit.AgentKit", return_value=mock_agent_kit), \
             patch("coinbase_agentkit_langchain.get_langchain_tools", return_value=mock_tools), \
             patch("langchain_openai.ChatOpenAI", return_value=MagicMock()), \
             patch("langgraph.prebuilt.create_react_agent", return_value=mock_agent), \
             patch.dict("os.environ", mock_env):
            mod = _load_solution()
            result = mod.create_multi_action_agent()

        assert result is not None
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_returns_tool_names_list(self):
        """create_multi_action_agent should include tool names in result."""
        mock_wallet = MagicMock()
        mock_agent_kit = MagicMock()

        mock_tool1 = MagicMock()
        mock_tool1.name = "get_balance"
        mock_tool2 = MagicMock()
        mock_tool2.name = "fetch_price"
        mock_tools = [mock_tool1, mock_tool2]

        mock_agent = MagicMock()
        mock_env = {"CDP_API_KEY_ID": "test-key", "CDP_API_KEY_SECRET": "test-secret"}

        with patch("coinbase_agentkit.CdpWalletProvider", return_value=mock_wallet), \
             patch("coinbase_agentkit.AgentKit", return_value=mock_agent_kit), \
             patch("coinbase_agentkit_langchain.get_langchain_tools", return_value=mock_tools), \
             patch("langchain_openai.ChatOpenAI", return_value=MagicMock()), \
             patch("langgraph.prebuilt.create_react_agent", return_value=mock_agent), \
             patch.dict("os.environ", mock_env):
            mod = _load_solution()
            result = mod.create_multi_action_agent()

        _, tool_names = result
        assert "get_balance" in tool_names
        assert "fetch_price" in tool_names

    def test_returns_none_on_error(self):
        """create_multi_action_agent should return None on failure."""
        with patch(
            "coinbase_agentkit.CdpWalletProvider",
            side_effect=Exception("Missing key"),
        ):
            mod = _load_solution()
            result = mod.create_multi_action_agent()
        assert result is None
