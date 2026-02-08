"""Tests for Module 07: AgentKit Fundamentals - Exercise 01: AgentKit Setup.

Tests the setup_agentkit() function with mocked AgentKit dependencies.
"""

from unittest.mock import MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_agentkit_setup_solution",
        "solutions/python/07-agentkit-fundamentals/ex01_agentkit_setup.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestSetupAgentkit:
    """Tests for setup_agentkit()."""

    def test_returns_dict_with_required_keys(self):
        """setup_agentkit should return a dict with wallet_address, network, tools."""
        mock_wallet = MagicMock()
        mock_wallet.get_address.return_value = "0x" + "ab" * 20
        mock_wallet.get_network.return_value = "base-sepolia"

        mock_tool = MagicMock()
        mock_tool.name = "get_balance"
        mock_agent_kit = MagicMock()
        mock_agent_kit.get_tools.return_value = [mock_tool]

        with patch("coinbase_agentkit.CdpWalletProvider", return_value=mock_wallet), \
             patch("coinbase_agentkit.AgentKit", return_value=mock_agent_kit):
            mod = _load_solution()
            result = mod.setup_agentkit()

        assert result is not None
        assert "wallet_address" in result
        assert "network" in result
        assert "tools" in result

    def test_tools_is_list_of_names(self):
        """setup_agentkit should return tool names as a list of strings."""
        mock_wallet = MagicMock()
        mock_wallet.get_address.return_value = "0xAddr"
        mock_wallet.get_network.return_value = "base-sepolia"

        mock_tool1 = MagicMock()
        mock_tool1.name = "get_balance"
        mock_tool2 = MagicMock()
        mock_tool2.name = "transfer"
        mock_agent_kit = MagicMock()
        mock_agent_kit.get_tools.return_value = [mock_tool1, mock_tool2]

        with patch("coinbase_agentkit.CdpWalletProvider", return_value=mock_wallet), \
             patch("coinbase_agentkit.AgentKit", return_value=mock_agent_kit):
            mod = _load_solution()
            result = mod.setup_agentkit()

        assert result["tools"] == ["get_balance", "transfer"]

    def test_returns_none_on_error(self):
        """setup_agentkit should return None when AgentKit fails."""
        with patch(
            "coinbase_agentkit.CdpWalletProvider",
            side_effect=Exception("Missing key"),
        ):
            mod = _load_solution()
            result = mod.setup_agentkit()
        assert result is None
