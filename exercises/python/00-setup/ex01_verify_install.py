"""
Exercise 01: Verify Installation
Module: 00 - Setup

Objective:
    Verify that all required Python packages are installed and importable.

Instructions:
    1. Import the CDP SDK client
    2. Import dotenv for environment variable management
    3. Return True from each function if the import succeeds

Run:
    python exercises/python/00-setup/ex01_verify_install.py
"""

import sys


def verify_cdp_sdk() -> bool:
    """Verify that the cdp-sdk package is installed and importable."""
    # TODO: Import CdpClient from the cdp package and return True
    # Hint: from cdp import CdpClient
    pass


def verify_dotenv() -> bool:
    """Verify that python-dotenv is installed."""
    # TODO: Import load_dotenv from dotenv and return True
    pass


def verify_httpx() -> bool:
    """Verify that httpx is installed."""
    # TODO: Import httpx and return True
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    results = {
        "cdp-sdk": verify_cdp_sdk(),
        "python-dotenv": verify_dotenv(),
        "httpx": verify_httpx(),
    }

    print("Package Verification Results:")
    print("-" * 40)
    all_ok = True
    for pkg, ok in results.items():
        status = "OK" if ok else "MISSING"
        print(f"  {pkg}: {status}")
        if not ok:
            all_ok = False

    print("-" * 40)
    if all_ok:
        print("All packages installed successfully!")
    else:
        print("Some packages are missing. Run: pip install -e '.[dev]'")
        sys.exit(1)
