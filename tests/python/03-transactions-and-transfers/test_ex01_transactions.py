"""Tests for Exercise 01: Faucet Funds (Module 03 - Transactions & Transfers).

Tests the solution which requests testnet ETH from the faucet.
All CDP API interactions are mocked.
"""

import sys
from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _load_solution():
    """Load the solution module dynamically."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_faucet_funds_solution",
        "solutions/python/03-transactions-and-transfers/ex01_faucet_funds.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _make_mock_client(address: str = "0x" + "ab" * 20):
    """Create a mock CdpClient with account and faucet support."""
    mock_account = MagicMock()
    mock_account.address = address
    mock_account.list_token_balances = AsyncMock(return_value=[])

    mock_faucet_result = MagicMock()
    mock_faucet_result.transaction_hash = "0x" + "ff" * 32

    mock_evm = AsyncMock()
    mock_evm.create_account = AsyncMock(return_value=mock_account)
    mock_evm.request_faucet = AsyncMock(return_value=mock_faucet_result)

    mock_client = AsyncMock()
    mock_client.evm = mock_evm
    mock_client.__aenter__ = AsyncMock(return_value=mock_client)
    mock_client.__aexit__ = AsyncMock(return_value=False)
    return mock_client, mock_evm, mock_account


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------
class TestRequestEthFromFaucet:
    """Tests for fund_account() ETH faucet request."""

    @pytest.mark.asyncio
    async def test_returns_tuple_of_address_and_tx(self):
        """fund_account() should return a dict with address and faucet_tx_hash."""
        mock_client, mock_evm, mock_account = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.fund_account()

        assert result is not None
        assert isinstance(result, dict)
        assert "address" in result
        assert "faucet_tx_hash" in result
        assert isinstance(result["address"], str)

    @pytest.mark.asyncio
    async def test_requests_eth_token(self):
        """fund_account() should request 'eth' token from faucet."""
        mock_client, mock_evm, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.fund_account()

        mock_evm.request_faucet.assert_called_once()
        call_kwargs = mock_evm.request_faucet.call_args
        assert call_kwargs.kwargs.get("token") == "eth"
        assert call_kwargs.kwargs.get("network") == "base-sepolia"


class TestRequestUsdcFromFaucet:
    """Tests for fund_account() balance querying."""

    @pytest.mark.asyncio
    async def test_returns_tuple_of_address_and_tx(self):
        """fund_account() should return dict with balances key."""
        mock_client, mock_evm, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.fund_account()

        assert result is not None
        assert "balances" in result

    @pytest.mark.asyncio
    async def test_requests_usdc_token(self):
        """fund_account() should query token balances after faucet."""
        mock_client, mock_evm, mock_account = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.fund_account()

        mock_account.list_token_balances.assert_called_once_with(
            network="base-sepolia"
        )
