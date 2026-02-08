"""Tests for Exercise 02: First API Call (Module 00 - Setup).

Tests the solution file which creates a CdpClient and calls
cdp.evm.create_account(). All CDP interactions are mocked.
"""

import sys
from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _load_solution():
    """Load the solution module dynamically."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex02_first_api_call_solution",
        "solutions/python/00-setup/ex02_first_api_call.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------
class TestFirstApiCall:
    """Tests for the first_api_call() async function."""

    @pytest.mark.asyncio
    async def test_first_api_call_returns_address(self):
        """first_api_call() should return a valid EVM address string."""
        mock_account = MagicMock()
        mock_account.address = "0x" + "a1" * 20  # 42-char hex address

        mock_evm = AsyncMock()
        mock_evm.create_account = AsyncMock(return_value=mock_account)

        mock_client = AsyncMock()
        mock_client.evm = mock_evm
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)

        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.first_api_call()

        assert result is not None
        assert isinstance(result, str)
        assert result.startswith("0x")
        assert len(result) == 42

    @pytest.mark.asyncio
    async def test_first_api_call_calls_create_account(self):
        """first_api_call() should call cdp.evm.create_account()."""
        mock_account = MagicMock()
        mock_account.address = "0x" + "bb" * 20

        mock_evm = AsyncMock()
        mock_evm.create_account = AsyncMock(return_value=mock_account)

        mock_client = AsyncMock()
        mock_client.evm = mock_evm
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)

        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.first_api_call()

        mock_evm.create_account.assert_called_once()
