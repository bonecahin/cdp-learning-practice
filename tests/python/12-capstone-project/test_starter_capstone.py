"""Tests for Module 12: Capstone Project.

Tests the CapstoneApp class structure and workflow with mocked CDP client.
"""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "starter_solution",
        "solutions/python/12-capstone-project/starter.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestCapstoneApp:
    """Tests for CapstoneApp class."""

    def test_class_exists(self):
        mod = _load_solution()
        assert hasattr(mod, "CapstoneApp")

    def test_init_sets_name(self):
        mod = _load_solution()
        app = mod.CapstoneApp("Test App")
        assert app.name == "Test App"
        assert app.accounts == []

    def test_has_required_methods(self):
        mod = _load_solution()
        app = mod.CapstoneApp("Test")
        assert hasattr(app, "setup")
        assert hasattr(app, "run")
        assert hasattr(app, "cleanup")
        assert callable(app.setup)
        assert callable(app.run)
        assert callable(app.cleanup)

    @pytest.mark.asyncio
    async def test_run_creates_accounts(self):
        mock_account1 = MagicMock()
        mock_account1.address = "0x" + "aa" * 20
        mock_account1.list_token_balances = AsyncMock(return_value=[])

        mock_account2 = MagicMock()
        mock_account2.address = "0x" + "bb" * 20
        mock_account2.list_token_balances = AsyncMock(return_value=[])

        mock_client = AsyncMock()
        mock_client.evm = AsyncMock()
        mock_client.evm.create_account = AsyncMock(
            side_effect=[mock_account1, mock_account2]
        )
        mock_client.evm.request_faucet = AsyncMock()
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)

        with patch("cdp.CdpClient", return_value=mock_client):
            mod = _load_solution()
            app = mod.CapstoneApp("Test")
            await app.run()

        assert len(app.accounts) == 2

    @pytest.mark.asyncio
    async def test_cleanup_runs_without_error(self):
        mod = _load_solution()
        app = mod.CapstoneApp("Test")
        await app.cleanup()  # Should not raise
