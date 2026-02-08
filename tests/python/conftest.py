"""Shared pytest fixtures for CDP Learning Platform exercises."""

import asyncio
import sys
import types
from unittest.mock import MagicMock, AsyncMock

import pytest
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------------------
# Register mock stubs for third-party SDK modules that are not installed
# locally.  This allows `unittest.mock.patch("cdp.CdpClient", ...)` to work
# without requiring `pip install cdp-sdk`.
# ---------------------------------------------------------------------------

_MOCK_MODULES = [
    "cdp",
    "cdp.policies",
    "cdp.policies.policy_models",
    "cdp.evm_transaction_types",
    "cdp.evm_call_types",
    "cdp.actions",
    "cdp.actions.evm",
    "cdp.actions.evm.swap",
    "coinbase_agentkit",
    "coinbase_agentkit.network",
    "coinbase_agentkit_langchain",
    "langchain_openai",
    "langgraph",
    "langgraph.prebuilt",
    "web3",
]

for _mod_name in _MOCK_MODULES:
    if _mod_name not in sys.modules:
        _mod = types.ModuleType(_mod_name)
        # Give each module a MagicMock as a fallback for attribute access
        _mod.__dict__.setdefault("__all__", [])
        sys.modules[_mod_name] = _mod

# Link child modules as attributes on their parent modules so that
# `unittest.mock.patch("parent.child.attr")` can traverse the dotted path.
for _mod_name in _MOCK_MODULES:
    if "." in _mod_name:
        _parent, _child = _mod_name.rsplit(".", 1)
        if _parent in sys.modules:
            setattr(sys.modules[_parent], _child, sys.modules[_mod_name])

# Ensure `cdp` sub-modules are properly linked
sys.modules["cdp"].CdpClient = MagicMock(name="CdpClient")
sys.modules["cdp"].parse_units = MagicMock(name="parse_units", side_effect=lambda v, d: int(float(v) * 10**d))

# Provide commonly imported names on sub-modules
sys.modules["cdp.policies.policy_models"].CreatePolicyOptions = MagicMock(name="CreatePolicyOptions")
sys.modules["cdp.policies.policy_models"].SignEvmTransactionRule = MagicMock(name="SignEvmTransactionRule")
sys.modules["cdp.policies.policy_models"].EthValueCriterion = MagicMock(name="EthValueCriterion")
sys.modules["cdp.policies.policy_models"].EvmAddressCriterion = MagicMock(name="EvmAddressCriterion")

sys.modules["cdp.evm_transaction_types"].TransactionRequestEIP1559 = MagicMock(name="TransactionRequestEIP1559")
sys.modules["cdp.evm_call_types"].EncodedCall = MagicMock(name="EncodedCall")
sys.modules["cdp.actions.evm.swap"].AccountSwapOptions = MagicMock(name="AccountSwapOptions")
sys.modules["cdp.actions.evm.swap"].SmartAccountSwapOptions = MagicMock(name="SmartAccountSwapOptions")

sys.modules["coinbase_agentkit"].AgentKit = MagicMock(name="AgentKit")
sys.modules["coinbase_agentkit"].AgentKitConfig = MagicMock(name="AgentKitConfig")
sys.modules["coinbase_agentkit"].CdpWalletProvider = MagicMock(name="CdpWalletProvider")
sys.modules["coinbase_agentkit"].CdpWalletProviderConfig = MagicMock(name="CdpWalletProviderConfig")
sys.modules["coinbase_agentkit"].cdp_api_action_provider = MagicMock(name="cdp_api_action_provider")
sys.modules["coinbase_agentkit"].pyth_action_provider = MagicMock(name="pyth_action_provider")
sys.modules["coinbase_agentkit"].ActionProvider = MagicMock(name="ActionProvider")
sys.modules["coinbase_agentkit"].create_action = MagicMock(name="create_action")
sys.modules["coinbase_agentkit"].action_provider = MagicMock(name="action_provider")
sys.modules["coinbase_agentkit"].action = MagicMock(name="action")
sys.modules["coinbase_agentkit"].WalletActionProvider = MagicMock(name="WalletActionProvider")
sys.modules["coinbase_agentkit"].CdpEvmWalletProvider = MagicMock(name="CdpEvmWalletProvider")
sys.modules["coinbase_agentkit"].CdpEvmWalletProviderConfig = MagicMock(name="CdpEvmWalletProviderConfig")
sys.modules["coinbase_agentkit.network"].Network = MagicMock(name="Network")

sys.modules["coinbase_agentkit_langchain"].get_langchain_tools = MagicMock(name="get_langchain_tools")

sys.modules["langchain_openai"].ChatOpenAI = MagicMock(name="ChatOpenAI")
sys.modules["langgraph.prebuilt"].create_react_agent = MagicMock(name="create_react_agent")

sys.modules["web3"].Web3 = MagicMock(name="Web3")
sys.modules["web3"].Web3.to_wei = MagicMock(name="Web3.to_wei", side_effect=lambda v, u: int(float(v) * 10**18))


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------





@pytest.fixture(scope="session")
async def cdp_client():
    """Provide a shared CDP client for the test session (requires real SDK)."""
    from cdp import CdpClient

    async with CdpClient() as client:
        yield client


@pytest.fixture
async def evm_account(cdp_client):
    """Create a fresh EVM account for each test."""
    account = await cdp_client.evm.create_account()
    return account


@pytest.fixture
async def funded_evm_account(cdp_client):
    """Create an EVM account with testnet ETH."""
    account = await cdp_client.evm.create_account()
    await cdp_client.evm.request_faucet(
        address=account.address, network="base-sepolia", token="eth"
    )
    return account
