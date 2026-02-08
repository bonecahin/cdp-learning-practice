"""Tests for Exercise 01: Verify Installation (Module 00 - Setup).

Tests the solution file which verifies that required packages are importable.
No CDP API calls are needed -- these are pure import checks.
"""

import sys
from unittest.mock import MagicMock

import pytest


def _load_solution():
    """Load the solution module dynamically."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex01_verify_install_solution",
        "solutions/python/00-setup/ex01_verify_install.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------
class TestVerifyInstall:
    """Tests for the verify_*() helper functions."""

    def test_verify_cdp_sdk_returns_bool(self):
        """verify_cdp_sdk() should return a boolean."""
        mod = _load_solution()
        result = mod.verify_cdp_sdk()
        assert isinstance(result, bool)

    def test_verify_cdp_sdk_true_when_installed(self):
        """verify_cdp_sdk() should return True when cdp package exists."""
        mod = _load_solution()
        # If cdp is installed in the test environment this is True;
        # if not, we mock it.
        try:
            import cdp  # noqa: F401
            assert mod.verify_cdp_sdk() is True
        except ImportError:
            # cdp not installed -- mock it
            sys.modules["cdp"] = MagicMock()
            try:
                # Re-load to pick up the mock
                mod2 = _load_solution()
                assert mod2.verify_cdp_sdk() is True
            finally:
                del sys.modules["cdp"]

    def test_verify_dotenv_returns_bool(self):
        """verify_dotenv() should return a boolean."""
        mod = _load_solution()
        result = mod.verify_dotenv()
        assert isinstance(result, bool)

    def test_verify_dotenv_true_when_installed(self):
        """verify_dotenv() should return True when dotenv is installed."""
        mod = _load_solution()
        # dotenv (python-dotenv) should be in the dev environment
        assert mod.verify_dotenv() is True

    def test_verify_httpx_returns_bool(self):
        """verify_httpx() should return a boolean."""
        mod = _load_solution()
        result = mod.verify_httpx()
        assert isinstance(result, bool)

    def test_verify_httpx_true_when_installed(self):
        """verify_httpx() should return True when httpx is installed."""
        mod = _load_solution()
        try:
            import httpx  # noqa: F401
            assert mod.verify_httpx() is True
        except ImportError:
            # httpx not installed -- mock it
            sys.modules["httpx"] = MagicMock()
            try:
                mod2 = _load_solution()
                assert mod2.verify_httpx() is True
            finally:
                del sys.modules["httpx"]
