"""Tests for Module 11: Data API - Query Balances.

Tests balance querying with mocked CDP client.
"""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_query_balances_solution",
        "solutions/python/11-data-api-and-webhooks/ex01_query_balances.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _make_mock_client():
    mock_balance_eth = MagicMock()
    mock_balance_eth.token.symbol = "ETH"
    mock_balance_eth.amount = "1000000000000000000"
    mock_balance_eth.token.decimals = 18

    mock_balance_usdc = MagicMock()
    mock_balance_usdc.token.symbol = "USDC"
    mock_balance_usdc.amount = "1000000"
    mock_balance_usdc.token.decimals = 6

    mock_account = AsyncMock()
    mock_account.address = "0x" + "ab" * 20
    mock_account.list_token_balances = AsyncMock(
        return_value=[mock_balance_eth, mock_balance_usdc]
    )

    mock_client = AsyncMock()
    mock_client.evm = AsyncMock()
    mock_client.evm.create_account = AsyncMock(return_value=mock_account)
    mock_client.evm.request_faucet = AsyncMock()
    mock_client.__aenter__ = AsyncMock(return_value=mock_client)
    mock_client.__aexit__ = AsyncMock(return_value=False)
    return mock_client


class TestQueryBalancesDataApi:
    """Tests for query_balances_data_api()."""

    @pytest.mark.asyncio
    async def test_returns_dict_with_required_keys(self):
        mock_client = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.query_balances_data_api()

        assert result is not None
        assert "address" in result
        assert "network" in result
        assert "balances" in result

    @pytest.mark.asyncio
    async def test_balances_contain_symbol_and_amount(self):
        mock_client = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.query_balances_data_api()

        assert len(result["balances"]) == 2
        symbols = [b["symbol"] for b in result["balances"]]
        assert "ETH" in symbols
        assert "USDC" in symbols

    @pytest.mark.asyncio
    async def test_network_is_base_sepolia(self):
        mock_client = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.query_balances_data_api()

        assert result["network"] == "base-sepolia"
