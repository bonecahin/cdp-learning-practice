"""Tests for Module 07: AgentKit Fundamentals - Exercise 02: Wallet Providers.

Tests compare_wallet_providers() with mocked wallet provider classes.
"""

from unittest.mock import MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex02_wallet_providers_solution",
        "solutions/python/07-agentkit-fundamentals/ex02_wallet_providers.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestCompareWalletProviders:
    """Tests for compare_wallet_providers()."""

    def test_returns_dict_with_basic_and_evm(self):
        """compare_wallet_providers should return dict with basic and evm keys."""
        mock_basic = MagicMock()
        mock_basic.get_address.return_value = "0x" + "aa" * 20
        mock_basic.get_network.return_value = "base-sepolia"

        mock_evm = MagicMock()
        mock_evm.get_address.return_value = "0x" + "bb" * 20
        mock_evm.get_network.return_value = "base-sepolia"

        with patch("coinbase_agentkit.CdpWalletProvider", return_value=mock_basic), \
             patch("coinbase_agentkit.CdpEvmWalletProvider", return_value=mock_evm):
            mod = _load_solution()
            result = mod.compare_wallet_providers()

        assert result is not None
        assert "basic" in result
        assert "evm" in result
        assert "address" in result["basic"]
        assert "address" in result["evm"]

    def test_providers_have_different_addresses(self):
        """The two providers should have different addresses."""
        mock_basic = MagicMock()
        mock_basic.get_address.return_value = "0x" + "aa" * 20
        mock_basic.get_network.return_value = "base-sepolia"

        mock_evm = MagicMock()
        mock_evm.get_address.return_value = "0x" + "bb" * 20
        mock_evm.get_network.return_value = "base-sepolia"

        with patch("coinbase_agentkit.CdpWalletProvider", return_value=mock_basic), \
             patch("coinbase_agentkit.CdpEvmWalletProvider", return_value=mock_evm):
            mod = _load_solution()
            result = mod.compare_wallet_providers()

        assert result["basic"]["address"] != result["evm"]["address"]

    def test_returns_none_on_error(self):
        """compare_wallet_providers should return None on failure."""
        with patch(
            "coinbase_agentkit.CdpWalletProvider",
            side_effect=Exception("No API key"),
        ):
            mod = _load_solution()
            result = mod.compare_wallet_providers()
        assert result is None
