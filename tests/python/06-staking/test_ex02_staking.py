"""Tests for Module 06: Staking - Exercise 02: Stake ETH.

Tests the staking request builder (pure function, no API calls needed).
"""

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex02_stake_eth_solution",
        "solutions/python/06-staking/ex02_stake_eth.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestBuildStakingRequest:
    """Tests for build_staking_request()."""

    @pytest.mark.asyncio
    async def test_returns_dict_with_action_stake(self):
        """build_staking_request should return a dict with action=stake."""
        mod = _load_solution()
        result = await mod.build_staking_request("0xTest")
        assert result is not None
        assert result["action"] == "stake"

    @pytest.mark.asyncio
    async def test_network_is_ethereum(self):
        """build_staking_request should target ethereum network."""
        mod = _load_solution()
        result = await mod.build_staking_request("0xTest")
        assert result["network"] == "ethereum"

    @pytest.mark.asyncio
    async def test_workflow_steps(self):
        """build_staking_request should include 4 workflow steps."""
        mod = _load_solution()
        result = await mod.build_staking_request("0xTest")
        assert len(result["workflow_steps"]) == 4
        assert "get_context" in result["workflow_steps"]
        assert "broadcast" in result["workflow_steps"]

    @pytest.mark.asyncio
    async def test_uses_provided_address(self):
        """build_staking_request should use the provided address."""
        mod = _load_solution()
        result = await mod.build_staking_request("0xMyAddress")
        assert result["staker_address"] == "0xMyAddress"
