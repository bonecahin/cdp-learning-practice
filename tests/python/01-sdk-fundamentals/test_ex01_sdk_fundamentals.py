"""Tests for Exercise 01: Configure Client (Module 01 - SDK Fundamentals).

Tests the solution which demonstrates configuring the CDP client using
the async context manager pattern. All API calls are mocked.
"""

import sys
from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _load_solution():
    """Load the solution module dynamically."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_configure_client_solution",
        "solutions/python/01-sdk-fundamentals/ex01_configure_client.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _make_mock_client(address: str = "0x" + "ab" * 20):
    """Create a mock CdpClient that returns an account with the given address."""
    mock_account = MagicMock()
    mock_account.address = address

    mock_evm = AsyncMock()
    mock_evm.create_account = AsyncMock(return_value=mock_account)

    mock_client = AsyncMock()
    mock_client.evm = mock_evm
    mock_client.__aenter__ = AsyncMock(return_value=mock_client)
    mock_client.__aexit__ = AsyncMock(return_value=False)
    return mock_client


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------
class TestConfigureFromEnv:
    """Tests for configure_and_verify()."""

    @pytest.mark.asyncio
    async def test_returns_address_string(self):
        """configure_and_verify() should return a dict with valid EVM addresses."""
        mock_client = _make_mock_client("0x" + "11" * 20)
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.configure_and_verify()

        assert result is not None
        assert isinstance(result, dict)
        assert result["default_account"].startswith("0x")
        assert len(result["default_account"]) == 42

    @pytest.mark.asyncio
    async def test_uses_async_context_manager(self):
        """configure_and_verify() should use CdpClient as async context manager."""
        mock_client = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.configure_and_verify()

        mock_client.__aenter__.assert_called_once()
        mock_client.__aexit__.assert_called_once()


class TestConfigureExplicit:
    """Tests for configure_and_verify() account creation."""

    @pytest.mark.asyncio
    async def test_returns_address_string(self):
        """configure_and_verify() should return dict with named_account."""
        mock_client = _make_mock_client("0x" + "22" * 20)
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.configure_and_verify()

        assert result is not None
        assert "named_account" in result
        assert result["named_account"].startswith("0x")
        assert len(result["named_account"]) == 42

    @pytest.mark.asyncio
    async def test_passes_explicit_credentials(self):
        """configure_and_verify() should create two accounts including a named one."""
        mock_client = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.configure_and_verify()

        # The solution calls create_account twice: once default, once with name
        assert mock_client.evm.create_account.call_count == 2
        calls = mock_client.evm.create_account.call_args_list
        # Second call should have name="sdk-fundamentals-test"
        assert calls[1].kwargs.get("name") == "sdk-fundamentals-test"
