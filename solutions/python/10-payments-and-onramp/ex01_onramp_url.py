"""
Exercise 01: Onramp URL Generation
Module: 10 - Payments & Onramp

Objective:
    Generate a Coinbase Onramp URL that lets users buy crypto with fiat.

Run:
    python exercises/python/10-payments-and-onramp/ex01_onramp_url.py

Docs:
    https://docs.cdp.coinbase.com/onramp-&-offramp/introduction/welcome
"""
from __future__ import annotations


import asyncio
import json
from urllib.parse import urlencode
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


async def generate_onramp_url() -> dict | None:
    """Generate a Coinbase Onramp URL for a destination address.

    Returns:
        Dict with 'destination_address' and 'onramp_url'.
    """
    try:
        async with CdpClient() as cdp:
            account = await cdp.evm.create_account()

            # Construct the Coinbase Onramp URL
            base_url = "https://pay.coinbase.com/buy/select-asset"
            params = {
                "destinationWallets": json.dumps(
                    [{"address": account.address, "blockchains": ["base"]}]
                ),
                "defaultAsset": "USDC",
                "defaultNetwork": "base",
            }
            url = f"{base_url}?{urlencode(params)}"

            return {
                "destination_address": account.address,
                "onramp_url": url,
            }
    except Exception as e:
        print(f"Error: {e}")
        return None


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(generate_onramp_url())
    if result:
        print(f"Destination: {result['destination_address']}")
        print(f"Onramp URL:  {result['onramp_url']}")
    else:
        print("Exercise incomplete - implement generate_onramp_url()")
