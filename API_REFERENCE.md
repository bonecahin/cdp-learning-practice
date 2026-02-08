# CDP SDK API Quick Reference

Verified API signatures from official CDP SDK documentation.

## Python SDK (`cdp-sdk`)

### Client Initialization
```python
from cdp import CdpClient
import asyncio

async with CdpClient() as cdp:
    # Use cdp.evm, cdp.solana, cdp.policies, cdp.end_user
    pass
```

### EVM Account Operations
```python
account = await cdp.evm.create_account()
account = await cdp.evm.create_account(name="MyAccount")
account = await cdp.evm.get_or_create_account(name="Account1")
account = await cdp.evm.import_account(private_key="0x...", name="MyAccount")
private_key = await cdp.evm.export_account(name="MyAccount")
# account.address -> "0x..."
```

### Solana Account Operations
```python
account = await cdp.solana.create_account()
account = await cdp.solana.get_or_create_account(name="Account1")
account = await cdp.solana.import_account(private_key="...", name="MyAccount")
private_key = await cdp.solana.export_account(name="MyAccount")
```

### Faucet
```python
await cdp.evm.request_faucet(address=account.address, network="base-sepolia", token="eth")
await cdp.solana.request_faucet(address=account.address, token="sol")
```

### Transfers
```python
from cdp import parse_units
from web3 import Web3

# ETH transfer
tx_hash = await sender.transfer(to="0x...", amount=Web3.to_wei("0.001", "ether"), token="eth", network="base-sepolia")

# USDC transfer
tx_hash = await sender.transfer(to="0x...", amount=parse_units("0.01", 6), token="usdc", network="base-sepolia")

# Transfer to account object
tx_hash = await sender.transfer(to=receiver, amount=parse_units("0.01", 6), token="usdc", network="base-sepolia")
```

### EVM Transactions (Low-level)
```python
from cdp.evm_transaction_types import TransactionRequestEIP1559

tx_hash = await cdp.evm.send_transaction(
    address=account.address,
    transaction=TransactionRequestEIP1559(to="0x...", value=amount),
    network="base-sepolia",
)
```

### Token Swaps
```python
from cdp.actions.evm.swap import AccountSwapOptions

# All-in-one swap
result = await account.swap(AccountSwapOptions(
    network="base", from_token="0x4200...", to_token="0x8335...",
    from_amount="1000000000000000000", slippage_bps=100
))

# Get price
price = await cdp.evm.get_swap_price(
    from_token="0x4200...", to_token="0x8335...",
    from_amount="1000000000000000000", network="base", taker="0x..."
)

# Quote then execute
quote = await account.quote_swap(from_token="0x4200...", to_token="0x8335...",
    from_amount="1000000000000000000", network="base", slippage_bps=100)
result = await quote.execute()
```

### Smart Accounts
```python
from cdp.evm_call_types import EncodedCall

owner = await cdp.evm.create_account()
smart_account = await cdp.evm.create_smart_account(owner=owner)
smart_account = await cdp.evm.get_or_create_smart_account(name="SA1", owner=owner)

user_op = await cdp.evm.send_user_operation(
    smart_account=smart_account, network="base-sepolia",
    calls=[EncodedCall(to="0x...", value=0, data="0x")]
)
receipt = await smart_account.wait_for_user_operation(user_op_hash=user_op.user_op_hash)
```

### Token Balances
```python
balances = await account.list_token_balances(network="base-sepolia")
```

### Policies
```python
from cdp.policies.policy_models import (CreatePolicyOptions, SignEvmTransactionRule,
    EthValueCriterion, EvmAddressCriterion)

policy = await cdp.policies.create_policy(policy=CreatePolicyOptions(
    scope="project", description="My Policy",
    rules=[SignEvmTransactionRule(action="accept", criteria=[
        EthValueCriterion(ethValue="1000000000000000000", operator="<=")
    ])]
))
policies = await cdp.policies.list_policies(scope="project")
await cdp.policies.delete_policy(id="policy_id")
```

---

## TypeScript SDK (`@coinbase/cdp-sdk`)

### Client Initialization
```typescript
import { CdpClient } from "@coinbase/cdp-sdk";
const cdp = new CdpClient();
```

### EVM Account Operations
```typescript
const account = await cdp.evm.createAccount();
const account = await cdp.evm.getOrCreateAccount({ name: "Account1" });
const account = await cdp.evm.importAccount({ privateKey: "0x...", name: "MyAccount" });
const privateKey = await cdp.evm.exportAccount({ name: "MyAccount" });
```

### Solana Account Operations
```typescript
const account = await cdp.solana.createAccount();
const account = await cdp.solana.getOrCreateAccount({ name: "Account1" });
```

### Faucet
```typescript
const faucetResp = await cdp.evm.requestFaucet({ address: account.address, network: "base-sepolia", token: "eth" });
const faucetResp = await cdp.solana.requestFaucet({ address: account.address, token: "sol" });
```

### Transfers
```typescript
import { parseUnits } from "viem";

const { transactionHash } = await sender.transfer({ to: "0x...", amount: 10000n, token: "usdc", network: "base-sepolia" });
const { transactionHash } = await sender.transfer({ to: receiver, amount: parseUnits("0.000001", 18), token: "0x4200...", network: "base-sepolia" });
```

### EVM Transactions (Low-level)
```typescript
import { parseEther } from "viem";

const { transactionHash } = await cdp.evm.sendTransaction({
    address: account.address, network: "base-sepolia",
    transaction: { to: "0x...", value: parseEther("0.000001") }
});
```

### Token Swaps
```typescript
const { transactionHash } = await account.swap({
    network: "base", fromToken: "0x4200...", toToken: "0x8335...",
    fromAmount: BigInt("1000000000000000000"), slippageBps: 100
});

const swapPrice = await cdp.evm.getSwapPrice({
    network: "base", fromToken: "0x4200...", toToken: "0x8335...",
    fromAmount: BigInt("1000000000000000000"), taker: "0x..."
});

const quote = await account.quoteSwap({ network: "base", fromToken: "0x4200...", toToken: "0x8335...",
    fromAmount: BigInt("1000000000000000000"), slippageBps: 100 });
const { transactionHash } = await quote.execute();
```

### Smart Accounts
```typescript
import { parseEther } from "viem";

const owner = await cdp.evm.createAccount();
const smartAccount = await cdp.evm.createSmartAccount({ owner });
const smartAccount = await cdp.evm.getOrCreateSmartAccount({ name: "SA1", owner });

const userOp = await cdp.evm.sendUserOperation({
    smartAccount, network: "base-sepolia",
    calls: [{ to: "0x...", value: parseEther("0"), data: "0x" }]
});
```

### Token Balances
```typescript
const balances = await account.listTokenBalances({ network: "base-sepolia" });
```

### Policies
```typescript
const policy = await cdp.policies.createPolicy({
    policy: { scope: "project", description: "My Policy",
        rules: [{ action: "accept", operation: "signEvmTransaction",
            criteria: [{ type: "ethValue", ethValue: "1000000000000000000", operator: "<=" }]
        }]
    }
});
const policies = await cdp.policies.listPolicies({ scope: "project" });
await cdp.policies.deletePolicy({ id: "policy_id" });
```
