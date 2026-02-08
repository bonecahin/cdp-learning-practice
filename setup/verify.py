"""Verify that the CDP Learning Platform environment is correctly configured."""

import sys
import os


def check_python_version():
    """Verify Python version >= 3.10."""
    major, minor = sys.version_info[:2]
    if major < 3 or (major == 3 and minor < 10):
        print(f"  FAIL: Python 3.10+ required, found {major}.{minor}")
        return False
    print(f"  OK: Python {major}.{minor}")
    return True


def check_packages():
    """Verify required packages are installed."""
    packages = [
        ("cdp", "cdp-sdk"),
        ("dotenv", "python-dotenv"),
        ("httpx", "httpx"),
    ]

    all_ok = True
    for import_name, package_name in packages:
        try:
            __import__(import_name)
            print(f"  OK: {package_name}")
        except ImportError:
            print(f"  FAIL: {package_name} not installed")
            all_ok = False

    # Optional packages (warn but don't fail)
    optional = [
        ("coinbase_agentkit", "coinbase-agentkit"),
        ("web3", "web3"),
        ("langchain_openai", "langchain-openai"),
        ("langgraph", "langgraph"),
        ("pytest", "pytest"),
    ]

    for import_name, package_name in optional:
        try:
            __import__(import_name)
            print(f"  OK: {package_name}")
        except ImportError:
            print(f"  WARN: {package_name} not installed (optional)")

    return all_ok


def check_env_file():
    """Verify .env file exists and contains required keys."""
    env_path = os.path.join(os.path.dirname(__file__), "..", ".env")
    env_path = os.path.abspath(env_path)

    if not os.path.exists(env_path):
        print("  FAIL: .env file not found")
        print("        Run: cp setup/.env.example .env")
        return False

    with open(env_path) as f:
        content = f.read()

    required_keys = ["CDP_API_KEY_ID", "CDP_API_KEY_SECRET"]
    all_ok = True

    for key in required_keys:
        if key not in content:
            print(f"  FAIL: {key} not found in .env")
            all_ok = False
        elif f"{key}=your_" in content or f"{key}=" not in content:
            print(f"  WARN: {key} appears to be a placeholder")
            all_ok = False
        else:
            print(f"  OK: {key} is set")

    return all_ok


def check_api_connectivity():
    """Test CDP API connectivity (only if keys are configured)."""
    try:
        from dotenv import load_dotenv

        load_dotenv()
    except ImportError:
        pass

    api_key_id = os.environ.get("CDP_API_KEY_ID", "")
    if not api_key_id or api_key_id.startswith("your_"):
        print("  SKIP: API keys not configured yet")
        return True  # Don't fail on missing keys during initial setup

    try:
        import asyncio
        from cdp import CdpClient

        async def test_connection():
            async with CdpClient() as cdp:
                account = await cdp.evm.create_account()
                return account is not None

        result = asyncio.run(test_connection())
        if result:
            print("  OK: CDP API connection successful")
        else:
            print("  FAIL: CDP API returned unexpected result")
        return result
    except Exception as e:
        print(f"  FAIL: CDP API connection failed: {e}")
        return False


def main():
    print("Checking Python version...")
    py_ok = check_python_version()

    print("\nChecking installed packages...")
    pkg_ok = check_packages()

    print("\nChecking environment configuration...")
    env_ok = check_env_file()

    print("\nChecking CDP API connectivity...")
    api_ok = check_api_connectivity()

    print("")
    if py_ok and pkg_ok:
        print("Core setup is valid.")
        if not env_ok:
            print("Configure your .env file to complete setup.")
    else:
        print("Setup has errors. Please fix the issues above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
