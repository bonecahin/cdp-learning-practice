"""Tests for Module 08: AgentKit Actions - Exercise 02: Custom Action Provider.

Tests create_custom_provider() with mocked AgentKit. The solution uses
the @action_provider and @action decorators which are mocked.
"""

from unittest.mock import MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex02_custom_action_provider_solution",
        "solutions/python/08-agentkit-actions/ex02_custom_action_provider.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestCreateCustomProvider:
    """Tests for create_custom_provider()."""

    def test_returns_dict_with_custom_tools(self):
        """create_custom_provider should return dict with custom_tools and total_tools."""
        mock_wallet = MagicMock()

        mock_tool = MagicMock()
        mock_tool.name = "check_price"
        mock_agent_kit = MagicMock()
        mock_agent_kit.get_tools.return_value = [mock_tool]

        with patch("coinbase_agentkit.CdpWalletProvider", return_value=mock_wallet), \
             patch("coinbase_agentkit.AgentKit", return_value=mock_agent_kit):
            mod = _load_solution()
            result = mod.create_custom_provider()

        assert result is not None
        assert "custom_tools" in result
        assert "total_tools" in result

    def test_total_tools_count(self):
        """create_custom_provider should report correct total tool count."""
        mock_wallet = MagicMock()

        mock_tool1 = MagicMock()
        mock_tool1.name = "check_price"
        mock_tool2 = MagicMock()
        mock_tool2.name = "get_balance"
        mock_agent_kit = MagicMock()
        mock_agent_kit.get_tools.return_value = [mock_tool1, mock_tool2]

        with patch("coinbase_agentkit.CdpWalletProvider", return_value=mock_wallet), \
             patch("coinbase_agentkit.AgentKit", return_value=mock_agent_kit):
            mod = _load_solution()
            result = mod.create_custom_provider()

        assert result["total_tools"] == 2

    def test_returns_none_on_error(self):
        """create_custom_provider should return None on failure."""
        with patch(
            "coinbase_agentkit.CdpWalletProvider",
            side_effect=Exception("Error"),
        ):
            mod = _load_solution()
            result = mod.create_custom_provider()
        assert result is None
