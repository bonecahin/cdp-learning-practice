"""Pre-configured CDP client for use across exercises."""

import os
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()


def get_cdp_client() -> CdpClient:
    """Return a configured CDP client using environment variables.

    Expects the following environment variables:
        CDP_API_KEY_ID: Your CDP API key ID
        CDP_API_KEY_SECRET: Your CDP API key secret
        CDP_WALLET_SECRET: Your wallet secret (for signing)

    Returns a CdpClient instance. Use as an async context manager:

        async with get_cdp_client() as cdp:
            account = await cdp.evm.create_account()
    """
    return CdpClient()
