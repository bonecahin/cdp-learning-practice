"""Tests for Exercise 01: Create EVM Account (Module 02 - Accounts & Wallets).

Tests the solution which creates an EVM account and requests faucet funds.
All CDP API interactions are mocked.
"""

import sys
from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _load_solution():
    """Load the solution module dynamically."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_create_evm_account_solution",
        "solutions/python/02-accounts-and-wallets/ex01_create_evm_account.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _make_mock_client(address: str = "0x" + "cd" * 20):
    """Create a mock CdpClient with EVM account and faucet support."""
    mock_account = MagicMock()
    mock_account.address = address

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
class TestCreateEvmAccount:
    """Tests for the create_evm_account() function."""

    @pytest.mark.asyncio
    async def test_returns_account_object(self):
        """create_evm_account() should return a dict with address."""
        mock_client, mock_evm, mock_account = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.create_evm_account()

        assert result is not None
        assert isinstance(result, dict)
        assert "address" in result

    @pytest.mark.asyncio
    async def test_account_has_valid_evm_address(self):
        """The returned dict should have a valid 0x-prefixed address."""
        addr = "0x" + "ab" * 20
        mock_client, _, _ = _make_mock_client(address=addr)
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.create_evm_account()

        assert result["address"].startswith("0x")
        assert len(result["address"]) == 42

    @pytest.mark.asyncio
    async def test_calls_create_account(self):
        """create_evm_account() should call cdp.evm.create_account()."""
        mock_client, mock_evm, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.create_evm_account()

        mock_evm.create_account.assert_called_once()


class TestGetFaucetFunds:
    """Tests for faucet request within create_evm_account()."""

    @pytest.mark.asyncio
    async def test_calls_request_faucet_with_correct_params(self):
        """create_evm_account() should call request_faucet with address, network, token."""
        addr = "0x" + "ee" * 20
        mock_client, mock_evm, _ = _make_mock_client(address=addr)
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.create_evm_account()

        mock_evm.request_faucet.assert_called_once_with(
            address=addr,
            network="base-sepolia",
            token="eth",
        )

    @pytest.mark.asyncio
    async def test_returns_faucet_result(self):
        """create_evm_account() should return dict with faucet_requested=True."""
        mock_client, _, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.create_evm_account()

        assert result is not None
        assert result["faucet_requested"] is True
