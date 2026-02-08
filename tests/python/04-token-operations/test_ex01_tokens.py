"""Tests for Exercise 01: Token Balances (Module 04 - Token Operations).

Tests the solution which queries token balances for an account.
All CDP API interactions are mocked.
"""

import sys
from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _load_solution():
    """Load the solution module dynamically."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_token_balances_solution",
        "solutions/python/04-token-operations/ex01_token_balances.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _make_mock_balance(symbol: str, amount: str, decimals: int):
    """Create a mock balance object."""
    mock_token = MagicMock()
    mock_token.symbol = symbol
    mock_token.decimals = decimals

    mock_balance = MagicMock()
    mock_balance.token = mock_token
    mock_balance.amount = amount
    return mock_balance


def _make_mock_client(address: str = "0x" + "ab" * 20):
    """Create a mock CdpClient with account, faucet, and balance support."""
    balances = [
        _make_mock_balance("ETH", "100000000000000000", 18),
        _make_mock_balance("USDC", "10000000", 6),
    ]

    mock_account = MagicMock()
    mock_account.address = address
    mock_account.list_token_balances = AsyncMock(return_value=balances)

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
class TestGetTokenBalances:
    """Tests for check_balances()."""

    @pytest.mark.asyncio
    async def test_returns_list(self):
        """check_balances() should return a list."""
        mock_client, _, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.check_balances()

        assert result is not None
        assert isinstance(result, list)

    @pytest.mark.asyncio
    async def test_returns_correct_number_of_balances(self):
        """check_balances() should return one entry per token."""
        mock_client, _, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.check_balances()

        assert len(result) == 2

    @pytest.mark.asyncio
    async def test_balance_dict_has_expected_keys(self):
        """Each balance dict should have symbol, raw_amount, decimals, and human_amount."""
        mock_client, _, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.check_balances()

        for balance in result:
            assert "symbol" in balance
            assert "raw_amount" in balance
            assert "decimals" in balance
            assert "human_amount" in balance

    @pytest.mark.asyncio
    async def test_balance_symbols_correct(self):
        """Balances should include ETH and USDC symbols."""
        mock_client, _, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.check_balances()

        symbols = {b["symbol"] for b in result}
        assert "ETH" in symbols
        assert "USDC" in symbols

    @pytest.mark.asyncio
    async def test_calls_list_token_balances(self):
        """check_balances() should call account.list_token_balances()."""
        mock_client, _, mock_account = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.check_balances()

        mock_account.list_token_balances.assert_called_once_with(
            network="base-sepolia"
        )

    @pytest.mark.asyncio
    async def test_requests_both_faucets(self):
        """check_balances() should request both ETH and USDC faucets."""
        mock_client, mock_evm, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.check_balances()

        assert mock_evm.request_faucet.call_count == 2
        call_tokens = [
            call.kwargs.get("token") for call in mock_evm.request_faucet.call_args_list
        ]
        assert "eth" in call_tokens
        assert "usdc" in call_tokens
