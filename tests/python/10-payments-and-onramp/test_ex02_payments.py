"""Tests for Module 10: Payments - x402 Server and Client.

Tests pure functions that don't require API calls.
"""

import json

import pytest


def _load_server_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex02_x402_server_solution",
        "solutions/python/10-payments-and-onramp/ex02_x402_server.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _load_client_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex03_x402_client_solution",
        "solutions/python/10-payments-and-onramp/ex03_x402_client.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestX402Server:
    """Tests for x402 server functions."""

    def test_create_payment_details_correct_amount(self):
        mod = _load_server_solution()
        details = mod.create_payment_details("0xRecipient", "1.50")
        assert details["amount"] == "1500000"
        assert details["asset"] == "USDC"
        assert details["version"] == "x402-v1"
        assert details["network"] == "eip155:8453"

    def test_create_payment_details_default_amount(self):
        mod = _load_server_solution()
        details = mod.create_payment_details("0xRecipient")
        assert details["amount"] == "10000"

    def test_build_402_response_status_code(self):
        mod = _load_server_solution()
        details = mod.create_payment_details("0xRecipient")
        response = mod.build_402_response(details)
        assert response["status_code"] == 402
        assert "X-Payment-Required" in response["headers"]

    def test_build_402_response_header_is_valid_json(self):
        mod = _load_server_solution()
        details = mod.create_payment_details("0xRecipient")
        response = mod.build_402_response(details)
        parsed = json.loads(response["headers"]["X-Payment-Required"])
        assert parsed["recipient"] == "0xRecipient"


class TestX402Client:
    """Tests for x402 client functions."""

    def test_parse_402_response_extracts_details(self):
        mod = _load_client_solution()
        headers = {
            "X-Payment-Required": json.dumps({
                "version": "x402-v1",
                "recipient": "0xAddr",
                "amount": "10000",
                "network": "eip155:8453",
                "asset": "USDC",
            })
        }
        result = mod.parse_402_response(402, headers)
        assert result is not None
        assert result["recipient"] == "0xAddr"

    def test_parse_non_402_returns_none(self):
        mod = _load_client_solution()
        result = mod.parse_402_response(200, {})
        assert result is None

    def test_build_payment_header_contains_payer(self):
        mod = _load_client_solution()
        details = {"recipient": "0xR", "amount": "100", "network": "eip155:8453", "asset": "USDC"}
        header = mod.build_payment_header(details, "0xPayer")
        assert "X-Payment" in header
        parsed = json.loads(header["X-Payment"])
        assert parsed["payer"] == "0xPayer"
