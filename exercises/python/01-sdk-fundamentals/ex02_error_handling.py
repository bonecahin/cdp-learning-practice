"""
Exercise 02: Error Handling
Module: 01 - SDK Fundamentals

Objective:
    Implement proper error handling for CDP API calls.
    Learn to catch and handle authentication errors, network errors,
    and rate limiting.

Instructions:
    1. Implement a function that safely creates an account with error handling
    2. Handle the case where API keys are invalid
    3. Implement a retry wrapper for transient failures

Run:
    python exercises/python/01-sdk-fundamentals/ex02_error_handling.py
"""

import asyncio
from typing import Any
from dotenv import load_dotenv

load_dotenv()


async def safe_create_account() -> dict:
    """Create an EVM account with comprehensive error handling.

    Returns:
        Dict with 'success' (bool), 'address' (str or None), 'error' (str or None).
    """
    # TODO: Import CdpClient from cdp
    # TODO: Wrap the client creation and account creation in try/except
    # TODO: Catch specific exceptions:
    #   - Exception for auth errors (401/403) -> return error message
    #   - Exception for network errors -> return error message
    #   - On success -> return the account address
    # TODO: Return {"success": bool, "address": str|None, "error": str|None}
    pass


async def retry_with_backoff(func, max_retries: int = 3) -> Any:
    """Execute an async function with exponential backoff retry.

    Args:
        func: An async callable to execute.
        max_retries: Maximum number of retry attempts.

    Returns:
        The result of the function call.
    """
    # TODO: Implement retry logic with exponential backoff
    # TODO: On each retry, wait 2^attempt seconds (e.g., 1s, 2s, 4s)
    # TODO: If all retries fail, raise the last exception
    # Hint: Use asyncio.sleep(2 ** attempt)
    pass


# --- DO NOT MODIFY BELOW ---
if __name__ == "__main__":
    result = asyncio.run(safe_create_account())
    if result:
        if result["success"]:
            print(f"Account created: {result['address']}")
        else:
            print(f"Error handled gracefully: {result['error']}")
    else:
        print("Exercise incomplete - implement safe_create_account()")
