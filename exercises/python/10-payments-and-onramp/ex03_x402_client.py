"""
Exercise: x402 Payment Client
Module: 10 - Payments & Onramp
Difficulty: Advanced

Objective:
    Build a client that handles x402 payment requests and pays for API access.

Instructions:
    1. Make an HTTP request to an x402-enabled endpoint
    2. Parse the 402 response to extract payment details
    3. Build a payment payload to send with the retry request

Hints:
    - Check for HTTP 402 status code
    - Parse X-Payment-Required header for payment details
    - AgentKit's http_action_provider handles this automatically

Docs:
    https://docs.cdp.coinbase.com/x402/welcome
"""
from __future__ import annotations


import json
from dotenv import load_dotenv

load_dotenv()


def parse_402_response(status_code: int, headers: dict) -> dict | None:
    """Parse an HTTP 402 response to extract payment details.

    Args:
        status_code: The HTTP status code.
        headers: The response headers dict.

    Returns:
        Payment details dict if 402, None otherwise.
    """
    # TODO: Check if status_code == 402
    # TODO: Parse the "X-Payment-Required" header as JSON
    # TODO: Return the parsed payment details
    # TODO: Return None if not a 402 response
    pass


def build_payment_header(payment_details: dict, payer_address: str) -> dict:
    """Build the payment header for the retry request.

    Args:
        payment_details: The parsed 402 payment requirements.
        payer_address: The address making the payment.

    Returns:
        Dict with the payment header to include in the retry request, or None.
    """
    # TODO: Build payment payload:
    #   {"payer": payer_address,
    #    "recipient": payment_details["recipient"],
    #    "amount": payment_details["amount"],
    #    "network": payment_details["network"],
    #    "asset": payment_details["asset"]}
    # TODO: Return {"X-Payment": json.dumps(payload)}
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    # Simulate a 402 response
    mock_headers = {
        "X-Payment-Required": json.dumps({
            "version": "x402-v1",
            "network": "eip155:8453",
            "recipient": "0xRecipient",
            "asset": "USDC",
            "amount": "10000",
            "description": "API access"
        })
    }

    details = parse_402_response(402, mock_headers)
    if details:
        print(f"Payment required: {details['amount']} {details['asset']}")
        header = build_payment_header(details, "0xMyAddress")
        if header:
            print(f"Payment header built: {list(header.keys())}")
    else:
        print("Exercise incomplete")
