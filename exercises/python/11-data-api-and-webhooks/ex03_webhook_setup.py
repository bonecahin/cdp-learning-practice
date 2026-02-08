"""
Exercise: Webhook Setup
Module: 11 - Data API & Webhooks
Difficulty: Advanced

Objective:
    Understand webhook configuration for real-time blockchain event notifications.

Instructions:
    1. Build a webhook configuration payload
    2. Understand event types and filters
    3. Build a webhook receiver handler

Hints:
    - Webhook event types: ERC20_TRANSFER, ERC721_TRANSFER, WALLET_ACTIVITY
    - Webhooks send POST requests to your notification_uri
    - Always respond with 200 quickly and process async

Docs:
    https://docs.cdp.coinbase.com/data/get-started/overview
"""

import json
from dotenv import load_dotenv

load_dotenv()


def build_webhook_config(
    notification_uri: str,
    event_type: str,
    network: str = "base-mainnet",
    filter_address: str = None,
):
    """Build a webhook configuration payload.

    Args:
        notification_uri: URL to receive webhook notifications.
        event_type: Type of event (e.g., "erc20_transfer").
        network: Network to monitor.
        filter_address: Optional address to filter events.

    Returns:
        Dict with webhook configuration, or None.
    """
    # TODO: Build config dict:
    #   {"notification_uri": notification_uri,
    #    "event_type": event_type,
    #    "network": network,
    #    "event_filters": [{"from_address": filter_address}] if filter_address else []}
    pass


def handle_webhook_payload(payload: dict) -> dict:
    """Process an incoming webhook notification payload.

    Args:
        payload: The webhook event payload.

    Returns:
        Dict with parsed event data, or None.
    """
    # TODO: Extract event type, network, and event-specific data from payload
    # TODO: Return structured dict: {"event_type": ..., "network": ..., "data": ...}
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    config = build_webhook_config(
        notification_uri="https://my-app.com/webhooks/cdp",
        event_type="erc20_transfer",
        filter_address="0x1234567890123456789012345678901234567890"
    )
    if config:
        print("Webhook config:")
        print(json.dumps(config, indent=2))

    # Test with mock payload
    mock_payload = {
        "event_type": "erc20_transfer",
        "network": "base-mainnet",
        "data": {
            "from": "0xSender",
            "to": "0xReceiver",
            "token": "USDC",
            "amount": "1000000"
        }
    }
    result = handle_webhook_payload(mock_payload)
    if result:
        print(f"\nParsed event: {result['event_type']}")
