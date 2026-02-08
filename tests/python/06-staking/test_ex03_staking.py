"""Tests for Module 06: Staking - Exercise 03: Staking Rewards.

Tests the rewards query builder and report formatter (pure functions).
"""

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex03_staking_rewards_solution",
        "solutions/python/06-staking/ex03_staking_rewards.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestBuildRewardsQuery:
    """Tests for build_rewards_query()."""

    @pytest.mark.asyncio
    async def test_returns_dict_with_network(self):
        """build_rewards_query should return dict with network=ethereum."""
        mod = _load_solution()
        result = await mod.build_rewards_query("0xTest", days=30)
        assert result is not None
        assert result["network"] == "ethereum"

    @pytest.mark.asyncio
    async def test_includes_expected_fields(self):
        """build_rewards_query should include 4 fields."""
        mod = _load_solution()
        result = await mod.build_rewards_query("0xTest", days=30)
        assert len(result["fields"]) == 4
        assert "date" in result["fields"]
        assert "amount" in result["fields"]

    @pytest.mark.asyncio
    async def test_uses_provided_address(self):
        """build_rewards_query should use the provided address."""
        mod = _load_solution()
        result = await mod.build_rewards_query("0xStaker")
        assert result["staker_address"] == "0xStaker"


class TestFormatRewardsReport:
    """Tests for format_rewards_report()."""

    def test_formats_rewards_into_report(self):
        """format_rewards_report should produce a readable report."""
        mod = _load_solution()
        rewards = [
            {"date": "2025-01-15", "amount": "0.0012", "validator": "Coinbase", "status": "claimed"},
            {"date": "2025-01-16", "amount": "0.0013", "validator": "Coinbase", "status": "claimed"},
        ]
        report = mod.format_rewards_report(rewards)
        assert "Staking Rewards Report" in report
        assert "0.0025" in report

    def test_empty_rewards_returns_message(self):
        """format_rewards_report should handle empty list gracefully."""
        mod = _load_solution()
        report = mod.format_rewards_report([])
        assert "No rewards data" in report
