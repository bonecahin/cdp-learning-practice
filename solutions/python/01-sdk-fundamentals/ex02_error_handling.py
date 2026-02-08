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
from cdp import CdpClient

load_dotenv()


async def safe_create_account() -> dict:
    """Create an EVM account with comprehensive error handling.

    Returns:
        Dict with 'success' (bool), 'address' (str or None), 'error' (str or None).
    """
    try:
        async with CdpClient() as cdp:
            account = await cdp.evm.create_account()
            return {"success": True, "address": account.address, "error": None}
    except Exception as e:
        error_msg = str(e)
        if "401" in error_msg or "403" in error_msg or "auth" in error_msg.lower():
            return {
                "success": False,
                "address": None,
                "error": f"Authentication error: {error_msg}",
            }
        elif "timeout" in error_msg.lower() or "connect" in error_msg.lower():
            return {
                "success": False,
                "address": None,
                "error": f"Network error: {error_msg}",
            }
        else:
            return {
                "success": False,
                "address": None,
                "error": f"Unexpected error: {error_msg}",
            }


async def retry_with_backoff(func, max_retries: int = 3) -> Any:
    """Execute an async function with exponential backoff retry.

    Args:
        func: An async callable to execute.
        max_retries: Maximum number of retry attempts.

    Returns:
        The result of the function call.
    """
    last_exception = None
    for attempt in range(max_retries):
        try:
            return await func()
        except Exception as e:
            last_exception = e
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                print(f"Attempt {attempt + 1} failed, retrying in {wait_time}s...")
                await asyncio.sleep(wait_time)
    raise last_exception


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
