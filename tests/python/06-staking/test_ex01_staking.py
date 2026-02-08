"""Tests for Module 06: Staking - Exercise 01: Staking Context.

Tests the staking context query with mocked CDP client.
"""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_staking_context_solution",
        "solutions/python/06-staking/ex01_staking_context.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestStakingContext:
    """Tests for get_staking_context()."""

    @pytest.mark.asyncio
    async def test_returns_dict_with_required_keys(self):
        """get_staking_context should return a dict with expected keys."""
        mock_account = MagicMock()
        mock_account.address = "0x" + "ab" * 20

        mock_context = MagicMock()

        mock_client = AsyncMock()
        mock_client.evm = AsyncMock()
        mock_client.evm.create_account = AsyncMock(return_value=mock_account)
        mock_client.evm.get_staking_context = AsyncMock(return_value=mock_context)
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)

        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.get_staking_context()

        assert result is not None
        assert "network" in result
        assert "asset" in result

    @pytest.mark.asyncio
    async def test_network_is_ethereum_mainnet(self):
        """get_staking_context should target ethereum-mainnet."""
        mock_account = MagicMock()
        mock_account.address = "0x" + "ab" * 20

        mock_context = MagicMock()

        mock_client = AsyncMock()
        mock_client.evm = AsyncMock()
        mock_client.evm.create_account = AsyncMock(return_value=mock_account)
        mock_client.evm.get_staking_context = AsyncMock(return_value=mock_context)
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)

        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.get_staking_context()

        assert result["network"] == "ethereum-mainnet"
        assert result["asset"] == "eth"

    @pytest.mark.asyncio
    async def test_includes_address(self):
        """get_staking_context should include the account address."""
        mock_account = MagicMock()
        mock_account.address = "0x" + "cd" * 20

        mock_context = MagicMock()

        mock_client = AsyncMock()
        mock_client.evm = AsyncMock()
        mock_client.evm.create_account = AsyncMock(return_value=mock_account)
        mock_client.evm.get_staking_context = AsyncMock(return_value=mock_context)
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)

        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.get_staking_context()

        assert result["address"] == mock_account.address
