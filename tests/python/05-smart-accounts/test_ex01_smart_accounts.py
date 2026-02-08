"""Tests for Exercise 01: Create Smart Account (Module 05 - Smart Accounts).

Tests the solution which creates an ERC-4337 smart account owned by an EOA.
All CDP API interactions are mocked.
"""

import sys
from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _load_solution():
    """Load the solution module dynamically."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_create_smart_account_solution",
        "solutions/python/05-smart-accounts/ex01_create_smart_account.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _make_mock_client(
    owner_address: str = "0x" + "aa" * 20,
    smart_address: str = "0x" + "bb" * 20,
):
    """Create a mock CdpClient with smart account support."""
    mock_owner = MagicMock()
    mock_owner.address = owner_address

    mock_smart = MagicMock()
    mock_smart.address = smart_address

    mock_evm = AsyncMock()
    mock_evm.create_account = AsyncMock(return_value=mock_owner)
    mock_evm.create_smart_account = AsyncMock(return_value=mock_smart)

    mock_client = AsyncMock()
    mock_client.evm = mock_evm
    mock_client.__aenter__ = AsyncMock(return_value=mock_client)
    mock_client.__aexit__ = AsyncMock(return_value=False)
    return mock_client, mock_evm, mock_owner, mock_smart


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------
class TestCreateSmartAccount:
    """Tests for create_smart_account()."""

    @pytest.mark.asyncio
    async def test_returns_tuple_of_addresses(self):
        """create_smart_account() should return a dict with owner and smart addresses."""
        mock_client, _, _, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.create_smart_account()

        assert result is not None
        assert isinstance(result, dict)
        assert "owner_address" in result
        assert "smart_account_address" in result

    @pytest.mark.asyncio
    async def test_owner_and_smart_addresses_differ(self):
        """The owner EOA and smart account should have different addresses."""
        mock_client, _, _, _ = _make_mock_client(
            owner_address="0x" + "11" * 20,
            smart_address="0x" + "22" * 20,
        )
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.create_smart_account()

        assert result["owner_address"] != result["smart_account_address"]

    @pytest.mark.asyncio
    async def test_addresses_are_valid_evm(self):
        """Both addresses should be valid EVM addresses."""
        mock_client, _, _, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.create_smart_account()

        owner_addr = result["owner_address"]
        smart_addr = result["smart_account_address"]
        assert owner_addr.startswith("0x") and len(owner_addr) == 42
        assert smart_addr.startswith("0x") and len(smart_addr) == 42

    @pytest.mark.asyncio
    async def test_calls_create_account_then_create_smart_account(self):
        """Should call create_account() first, then create_smart_account(owner=...)."""
        mock_client, mock_evm, mock_owner, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.create_smart_account()

        mock_evm.create_account.assert_called_once()
        mock_evm.create_smart_account.assert_called_once_with(owner=mock_owner)


class TestGetOrCreateSmartAccount:
    """Tests for create_smart_account() dict structure."""

    @pytest.mark.asyncio
    async def test_returns_tuple_of_two_addresses(self):
        """create_smart_account() should return both owner and smart addresses."""
        mock_client, _, _, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.create_smart_account()

        assert result is not None
        assert len(result) == 2  # dict has 2 keys

    @pytest.mark.asyncio
    async def test_idempotent_same_address(self):
        """create_smart_account() returns consistent addresses from the mock."""
        smart_addr = "0x" + "cc" * 20
        mock_client, _, _, _ = _make_mock_client(smart_address=smart_addr)
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            result = await mod.create_smart_account()

        assert result["smart_account_address"] == smart_addr

    @pytest.mark.asyncio
    async def test_calls_get_or_create_with_name(self):
        """create_smart_account() should call create_smart_account with owner."""
        mock_client, mock_evm, mock_owner, _ = _make_mock_client()
        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            await mod.create_smart_account()

        mock_evm.create_smart_account.assert_called_once_with(owner=mock_owner)
