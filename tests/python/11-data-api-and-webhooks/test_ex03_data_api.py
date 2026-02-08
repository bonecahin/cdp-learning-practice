"""Tests for Module 11: Data API - Webhook Setup.

Tests pure webhook configuration functions (no API calls needed).
"""

import json

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex03_webhook_setup_solution",
        "solutions/python/11-data-api-and-webhooks/ex03_webhook_setup.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestBuildWebhookConfig:
    """Tests for build_webhook_config()."""

    def test_basic_config(self):
        mod = _load_solution()
        config = mod.build_webhook_config(
            notification_uri="https://example.com/hook",
            event_type="erc20_transfer",
        )
        assert config["notification_uri"] == "https://example.com/hook"
        assert config["event_type"] == "erc20_transfer"
        assert config["network"] == "base-mainnet"
        assert config["event_filters"] == []

    def test_config_with_filter(self):
        mod = _load_solution()
        config = mod.build_webhook_config(
            notification_uri="https://example.com/hook",
            event_type="erc20_transfer",
            filter_address="0xFilterAddr",
        )
        assert len(config["event_filters"]) == 1
        assert config["event_filters"][0]["from_address"] == "0xFilterAddr"

    def test_custom_network(self):
        mod = _load_solution()
        config = mod.build_webhook_config(
            notification_uri="https://example.com/hook",
            event_type="wallet_activity",
            network="ethereum-mainnet",
        )
        assert config["network"] == "ethereum-mainnet"


class TestHandleWebhookPayload:
    """Tests for handle_webhook_payload()."""

    def test_extracts_event_data(self):
        mod = _load_solution()
        payload = {
            "event_type": "erc20_transfer",
            "network": "base-mainnet",
            "data": {"from": "0xA", "to": "0xB", "amount": "1000000"},
        }
        result = mod.handle_webhook_payload(payload)
        assert result["event_type"] == "erc20_transfer"
        assert result["network"] == "base-mainnet"
        assert result["data"]["from"] == "0xA"

    def test_handles_missing_data_field(self):
        mod = _load_solution()
        payload = {"event_type": "test", "network": "base-mainnet"}
        result = mod.handle_webhook_payload(payload)
        assert result["data"] == {}
