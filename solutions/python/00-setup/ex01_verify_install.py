"""Solution: Exercise 01 - Verify Installation"""

import sys


def verify_cdp_sdk() -> bool:
    try:
        from cdp import CdpClient  # noqa: F401
        return True
    except ImportError:
        return False


def verify_dotenv() -> bool:
    try:
        from dotenv import load_dotenv  # noqa: F401
        return True
    except ImportError:
        return False


def verify_httpx() -> bool:
    try:
        import httpx  # noqa: F401
        return True
    except ImportError:
        return False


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
