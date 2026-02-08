"""Tests for Module 07: AgentKit Fundamentals - Exercise 03: Basic Agent.

Tests run_basic_agent() with mocked AgentKit tools.
"""

from unittest.mock import MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex03_basic_agent_solution",
        "solutions/python/07-agentkit-fundamentals/ex03_basic_agent.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestRunBasicAgent:
    """Tests for run_basic_agent()."""

    def test_returns_dict_with_wallet_details_and_balance(self):
        """run_basic_agent should return dict with wallet_details and balance."""
        mock_wallet_tool = MagicMock()
        mock_wallet_tool.name = "get_wallet_details"
        mock_wallet_tool.func.return_value = "Address: 0xTest, Network: base-sepolia"

        mock_balance_tool = MagicMock()
        mock_balance_tool.name = "get_balance"
        mock_balance_tool.func.return_value = "1.5 ETH"

        mock_agent_kit = MagicMock()
        mock_agent_kit.get_tools.return_value = [mock_wallet_tool, mock_balance_tool]

        with patch("coinbase_agentkit.AgentKit", return_value=mock_agent_kit):
            mod = _load_solution()
            result = mod.run_basic_agent()

        assert result is not None
        assert "wallet_details" in result
        assert "balance" in result

    def test_invokes_wallet_details_tool(self):
        """run_basic_agent should call the get_wallet_details tool."""
        mock_wallet_tool = MagicMock()
        mock_wallet_tool.name = "get_wallet_details"
        mock_wallet_tool.func.return_value = "details"

        mock_balance_tool = MagicMock()
        mock_balance_tool.name = "get_balance"
        mock_balance_tool.func.return_value = "0 ETH"

        mock_agent_kit = MagicMock()
        mock_agent_kit.get_tools.return_value = [mock_wallet_tool, mock_balance_tool]

        with patch("coinbase_agentkit.AgentKit", return_value=mock_agent_kit):
            mod = _load_solution()
            mod.run_basic_agent()

        mock_wallet_tool.func.assert_called_once()

    def test_returns_none_on_error(self):
        """run_basic_agent should return None when AgentKit fails."""
        with patch(
            "coinbase_agentkit.AgentKit",
            side_effect=Exception("Not configured"),
        ):
            mod = _load_solution()
            result = mod.run_basic_agent()
        assert result is None
