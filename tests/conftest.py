"""Shared fixtures and configuration for CDP Learning Platform tests."""

import os
import pytest
from dotenv import load_dotenv

load_dotenv()


def pytest_configure(config):
    """Register custom markers."""
    config.addinivalue_line("markers", "slow: marks tests that make real API calls")
    config.addinivalue_line("markers", "requires_api_key: marks tests requiring CDP API keys")


@pytest.fixture(scope="session")
def has_api_keys():
    """Check if CDP API keys are configured."""
    key_id = os.environ.get("CDP_API_KEY_ID", "")
    key_secret = os.environ.get("CDP_API_KEY_SECRET", "")
    return bool(key_id and key_secret and not key_id.startswith("your_"))


@pytest.fixture(autouse=True)
def skip_without_api_keys(request, has_api_keys):
    """Auto-skip tests marked with requires_api_key if keys aren't configured."""
    if request.node.get_closest_marker("requires_api_key"):
        if not has_api_keys:
            pytest.skip("CDP API keys not configured")
