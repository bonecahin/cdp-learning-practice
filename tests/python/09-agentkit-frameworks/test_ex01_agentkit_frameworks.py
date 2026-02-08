"""Tests for Module 09: AgentKit Frameworks - LangChain Agent.

Mocks all external dependencies (AgentKit, LangChain, OpenAI) to test
the solution structure without requiring API keys.
"""

from unittest.mock import MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_langchain_agent_solution",
        "solutions/python/09-agentkit-frameworks/ex01_langchain_agent.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestBuildLangchainAgent:
    """Tests for build_langchain_agent()."""

    def test_returns_agent_when_deps_available(self):
        mock_wallet = MagicMock()
        mock_agent_kit = MagicMock()
        mock_tools = [MagicMock(name="tool1"), MagicMock(name="tool2")]
        mock_agent = MagicMock()

        with (
            patch(
                "coinbase_agentkit.CdpWalletProvider", return_value=mock_wallet
            ),
            patch(
                "coinbase_agentkit.AgentKit", return_value=mock_agent_kit
            ),
            patch(
                "coinbase_agentkit_langchain.get_langchain_tools",
                return_value=mock_tools,
            ),
            patch("langchain_openai.ChatOpenAI", return_value=MagicMock()),
            patch(
                "langgraph.prebuilt.create_react_agent",
                return_value=mock_agent,
            ),
        ):
            mod = _load_solution()
            result = mod.build_langchain_agent()

        assert result is not None

    def test_returns_none_on_error(self):
        with patch(
            "coinbase_agentkit.CdpWalletProvider",
            side_effect=Exception("Missing key"),
        ):
            mod = _load_solution()
            result = mod.build_langchain_agent()
        assert result is None


class TestChatWithAgent:
    """Tests for chat_with_agent()."""

    def test_returns_response_string(self):
        mock_agent = MagicMock()
        mock_message = MagicMock()
        mock_message.content = "Your balance is 0.1 ETH"
        mock_agent.invoke.return_value = {"messages": [mock_message]}

        mod = _load_solution()
        result = mod.chat_with_agent(mock_agent, "What is my balance?")
        assert result == "Your balance is 0.1 ETH"

    def test_invokes_agent_with_user_message(self):
        mock_agent = MagicMock()
        mock_message = MagicMock()
        mock_message.content = "response"
        mock_agent.invoke.return_value = {"messages": [mock_message]}

        mod = _load_solution()
        mod.chat_with_agent(mock_agent, "test message")

        mock_agent.invoke.assert_called_once()
        call_args = mock_agent.invoke.call_args[0][0]
        assert "messages" in call_args
