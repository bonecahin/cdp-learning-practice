"""CDP Learning Platform - shared utilities."""

from .cdp_client import get_cdp_client
from .network_config import (
    BASE_SEPOLIA,
    BASE_MAINNET,
    ETHEREUM_MAINNET,
    SOLANA_DEVNET,
    USDC_BASE_SEPOLIA,
)

__all__ = [
    "get_cdp_client",
    "BASE_SEPOLIA",
    "BASE_MAINNET",
    "ETHEREUM_MAINNET",
    "SOLANA_DEVNET",
    "USDC_BASE_SEPOLIA",
]
