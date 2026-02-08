"""
Exercise: x402 Payment Server
Module: 10 - Payments & Onramp
Difficulty: Advanced

Objective:
    Build a simple HTTP server that requires x402 stablecoin payments.

Instructions:
    1. Create an endpoint that returns 402 Payment Required
    2. Include payment details in the response headers
    3. Verify payment before serving content

Hints:
    - HTTP 402 is the "Payment Required" status code
    - Payment details go in response headers
    - x402 uses CAIP-2 network identifiers (e.g., eip155:8453 for Base)

Docs:
    https://docs.cdp.coinbase.com/x402/welcome
"""

from dotenv import load_dotenv

load_dotenv()


def create_payment_details(recipient_address: str, amount_usdc: str = "0.01"):
    """Create x402 payment requirement details.

    Args:
        recipient_address: The address to receive payment.
        amount_usdc: Amount of USDC required (human-readable).

    Returns:
        Dict with payment details for the 402 response, or None.
    """
    # TODO: Convert USDC amount to raw units (6 decimals): int(float(amount_usdc) * 1_000_000)
    # TODO: Return payment details dict:
    #   {"version": "x402-v1",
    #    "network": "eip155:8453",  # Base mainnet
    #    "recipient": recipient_address,
    #    "asset": "USDC",
    #    "amount": str(raw_amount),
    #    "description": "API access fee"}
    pass


def build_402_response(payment_details: dict) -> dict:
    """Build an HTTP 402 response with payment details.

    Args:
        payment_details: The payment requirement details.

    Returns:
        Dict with status_code and headers for the 402 response, or None.
    """
    # TODO: Return {"status_code": 402,
    #               "headers": {"X-Payment-Required": json.dumps(payment_details)},
    #               "body": {"error": "Payment required", "details": payment_details}}
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    details = create_payment_details("0x1234567890123456789012345678901234567890")
    if details:
        print("Payment details:")
        for k, v in details.items():
            print(f"  {k}: {v}")

        response = build_402_response(details)
        if response:
            print(f"\nHTTP {response['status_code']} response built")
    else:
        print("Exercise incomplete")
