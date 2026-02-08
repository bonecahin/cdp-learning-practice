"""Tests for Module 10: Payments - Onramp URL Generation.

Tests the onramp URL construction logic with mocked CDP client.
"""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_onramp_url_solution",
        "solutions/python/10-payments-and-onramp/ex01_onramp_url.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestGenerateOnrampUrl:
    """Tests for generate_onramp_url()."""

    @pytest.mark.asyncio
    async def test_returns_dict_with_required_keys(self):
        mock_account = MagicMock()
        mock_account.address = "0x" + "ab" * 20

        mock_client = AsyncMock()
        mock_client.evm = AsyncMock()
        mock_client.evm.create_account = AsyncMock(return_value=mock_account)
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)

        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.generate_onramp_url()

        assert result is not None
        assert "destination_address" in result
        assert "onramp_url" in result

    @pytest.mark.asyncio
    async def test_url_contains_destination_address(self):
        mock_account = MagicMock()
        mock_account.address = "0x" + "ab" * 20

        mock_client = AsyncMock()
        mock_client.evm = AsyncMock()
        mock_client.evm.create_account = AsyncMock(return_value=mock_account)
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)

        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.generate_onramp_url()

        assert mock_account.address in result["onramp_url"]
        assert "pay.coinbase.com" in result["onramp_url"]
