"""Tests for Module 08: AgentKit Actions - Exercise 01: Built-in Actions.

Tests explore_action_providers() with mocked AgentKit.
"""

from unittest.mock import MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_builtin_actions_solution",
        "solutions/python/08-agentkit-actions/ex01_builtin_actions.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestExploreActionProviders:
    """Tests for explore_action_providers()."""

    def test_returns_dict_with_providers_and_tools(self):
        """explore_action_providers should return dict with providers and all_tools."""
        mock_wallet = MagicMock()

        mock_tool1 = MagicMock()
        mock_tool1.name = "get_balance"
        mock_tool2 = MagicMock()
        mock_tool2.name = "transfer"
        mock_agent_kit = MagicMock()
        mock_agent_kit.get_tools.return_value = [mock_tool1, mock_tool2]

        with patch("coinbase_agentkit.CdpWalletProvider", return_value=mock_wallet), \
             patch("coinbase_agentkit.AgentKit", return_value=mock_agent_kit):
            mod = _load_solution()
            result = mod.explore_action_providers()

        assert result is not None
        assert "providers" in result
        assert "all_tools" in result
        assert isinstance(result["all_tools"], list)

    def test_includes_wallet_action_provider(self):
        """explore_action_providers should include WalletActionProvider."""
        mock_wallet = MagicMock()
        mock_agent_kit = MagicMock()
        mock_agent_kit.get_tools.return_value = []

        with patch("coinbase_agentkit.CdpWalletProvider", return_value=mock_wallet), \
             patch("coinbase_agentkit.AgentKit", return_value=mock_agent_kit):
            mod = _load_solution()
            result = mod.explore_action_providers()

        assert "WalletActionProvider" in result["providers"]

    def test_returns_none_on_error(self):
        """explore_action_providers should return None on failure."""
        with patch(
            "coinbase_agentkit.CdpWalletProvider",
            side_effect=Exception("Error"),
        ):
            mod = _load_solution()
            result = mod.explore_action_providers()
        assert result is None
