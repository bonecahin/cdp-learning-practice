"""Common test utilities for exercise validation."""

import asyncio
import functools


def run_async(coro):
    """Run an async function synchronously. Useful for test helpers."""
    return asyncio.run(coro)


def async_test(func):
    """Decorator to run an async test function."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return asyncio.run(func(*args, **kwargs))
    return wrapper


def is_valid_evm_address(address: str) -> bool:
    """Check if a string is a valid EVM address format."""
    if not isinstance(address, str):
        return False
    if not address.startswith("0x"):
        return False
    if len(address) != 42:
        return False
    try:
        int(address, 16)
        return True
    except ValueError:
        return False


def is_valid_solana_address(address: str) -> bool:
    """Check if a string looks like a valid Solana address (base58, 32-44 chars)."""
    if not isinstance(address, str):
        return False
    if len(address) < 32 or len(address) > 44:
        return False
    import re
    return bool(re.match(r'^[1-9A-HJ-NP-Za-km-z]+$', address))


def is_valid_tx_hash(tx_hash: str) -> bool:
    """Check if a string is a valid EVM transaction hash."""
    if not isinstance(tx_hash, str):
        return False
    if not tx_hash.startswith("0x"):
        return False
    if len(tx_hash) != 66:
        return False
    try:
        int(tx_hash, 16)
        return True
    except ValueError:
        return False
