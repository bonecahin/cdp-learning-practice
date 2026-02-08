# CDP Learning Platform - Setup Guide

Complete setup instructions for the CDP Learning Platform. Follow each section in order.

---

## 1. System Requirements

| Requirement | Minimum Version | Check Command |
|-------------|----------------|---------------|
| Python | >= 3.10 | `python3 --version` |
| pip | >= 22 | `pip --version` |
| Node.js | >= 22 | `node --version` |
| npm | >= 9 | `npm --version` |
| Git | >= 2.30 | `git --version` |

**Recommended:** Python 3.11 for best compatibility.

## 2. Create a CDP Portal Account

The CDP Portal is where you manage your API keys, projects, and wallet secrets.

1. Navigate to [portal.cdp.coinbase.com](https://portal.cdp.coinbase.com/)
2. Sign in with your Coinbase account, or create a new one
3. Once signed in, you'll see the CDP Dashboard

## 3. Generate API Credentials

You need two credentials: an **API Key** and a **Wallet Secret**.

### API Key

1. In the CDP Portal, navigate to the **API Keys** section
2. Click **Create API Key**
3. Give your key a descriptive name (e.g., "CDP Learning Platform")
4. **Download the API key file immediately** when prompted
   - The secret is only displayed once and cannot be retrieved later
   - For this learning platform, downloading the key file is fine
   - For production applications, use environment variables instead
5. Store the downloaded file securely

### Wallet Secret

1. In the CDP Portal, navigate to the **Wallet** section
2. Create or retrieve your Wallet Secret
3. In Server Wallet v2, a single Wallet Secret is used across all accounts (both EVM and Solana)
4. Store this value securely

> **Security Note:** Never commit your API keys or wallet secrets to version control. The `.gitignore` file in this project is configured to exclude `.env` files and key files.

## 4. Clone and Install

### Quick Setup (Recommended)

```bash
# Clone the repository
git clone <repo-url>
cd cdp

# Run the automated setup script (sets up both Python and Node.js)
bash setup/install.sh
```

The setup script will:
1. Check Python and Node.js versions
2. Create a Python virtual environment (`.venv/`)
3. Install Python dependencies from `pyproject.toml`
4. Install Node.js dependencies from `package.json`
5. Copy `.env.example` to `.env` (if not already present)
6. Run verification scripts for both environments

### Manual Setup

If you prefer to set up manually:

```bash
# Clone the repository
git clone <repo-url>
cd cdp

# --- Python ---
python3 -m venv .venv
source .venv/bin/activate    # macOS/Linux
# .venv\Scripts\activate     # Windows
pip install -e ".[dev]"

# --- TypeScript ---
npm install

# --- Environment ---
cp setup/.env.example .env
```

### What Gets Installed

**Python dependencies (`pyproject.toml`):**

| Package | Purpose |
|---------|---------|
| `cdp-sdk` (>=1.39.1) | CDP Python SDK |
| `coinbase-agentkit` | AgentKit framework for AI agents |
| `coinbase-agentkit-langchain` | LangChain integration for AgentKit |
| `langchain-openai` | OpenAI LLM for agent modules |
| `langgraph` | Agent execution graphs |
| `python-dotenv` | Environment variable management |
| `httpx` | HTTP client for API exercises |
| `pytest` (>=8.0) | Test runner |
| `pytest-asyncio` | Async test support |
| `ruff` | Linting and formatting |
| `mypy` | Type checking |

**TypeScript dependencies (`package.json`):**

| Package | Purpose |
|---------|---------|
| `@coinbase/cdp-sdk` (^1.40.1) | CDP TypeScript SDK |
| `@coinbase/agentkit` | AgentKit framework |
| `@coinbase/agentkit-langchain` | LangChain integration |
| `@langchain/openai` | OpenAI LLM for agents |
| `@langchain/langgraph` | Agent execution graphs |
| `dotenv` | Environment variable management |
| `zod` | Schema validation |
| `typescript` (^5.5) | TypeScript compiler |
| `tsx` | TypeScript execution |
| `vitest` | Test runner |

## 5. Environment Configuration

Open `.env` in your editor and fill in your credentials:

```env
# CDP API Credentials (required)
# Get these from https://portal.cdp.coinbase.com/
CDP_API_KEY_ID=your_api_key_id
CDP_API_KEY_SECRET=your_api_key_secret

# Wallet Secret (required for server wallet operations)
CDP_WALLET_SECRET=your_wallet_secret

# Network Configuration (optional, defaults to base-sepolia)
CDP_NETWORK_ID=base-sepolia

# OpenAI API Key (required for AgentKit modules 07-09)
OPENAI_API_KEY=your_openai_api_key
```

### Environment Variable Reference

| Variable | Required | Used In | Description |
|----------|----------|---------|-------------|
| `CDP_API_KEY_ID` | Yes | All modules | Your CDP API key ID |
| `CDP_API_KEY_SECRET` | Yes | All modules | Your CDP API key secret |
| `CDP_WALLET_SECRET` | Yes | Modules 02+ | Wallet secret for signing |
| `CDP_NETWORK_ID` | No | All modules | Network to use (default: `base-sepolia`) |
| `OPENAI_API_KEY` | Modules 07-09 | AgentKit | OpenAI key for AI agent exercises |

## 6. VS Code Setup (Recommended)

This project includes VS Code configuration for the best development experience in both languages.

### Recommended Extensions

The project includes `.vscode/extensions.json` which will prompt you to install:

| Extension | ID | Purpose |
|-----------|-----|---------|
| Python | `ms-python.python` | Python language support |
| Pylance | `ms-python.vscode-pylance` | Python IntelliSense |
| Ruff | `charliermarsh.ruff` | Python linting and formatting |
| Python Debugger | `ms-python.debugpy` | Debug Python exercises |
| ESLint | `dbaeumer.vscode-eslint` | TypeScript linting |

### Workspace Settings

The `.vscode/settings.json` configures:
- Python interpreter path pointing to `.venv/bin/python`
- pytest as the Python test runner
- Ruff as the Python formatter with format-on-save
- TypeScript format-on-save
- `solutions/`, `__pycache__/`, and `node_modules/` hidden from file explorer

### Debug & Run Configurations

The `.vscode/launch.json` provides:
- **Run Python Exercise** - Run the currently open `.py` file
- **Debug Python Exercise** - Debug with breakpoints
- **Run TypeScript Exercise** - Run the currently open `.ts` file with `tsx`
- **Debug TypeScript Exercise** - Debug TypeScript with breakpoints
- **Run Tests for Current Module** - Run pytest or vitest

## 7. Verify Your Setup

```bash
# Activate Python virtual environment (if not already active)
source .venv/bin/activate

# Verify Python environment
python setup/verify.py

# Verify TypeScript environment
npx tsx setup/verify.ts
```

**Expected output (Python):**

```
Checking Python version...
  OK: Python 3.11
Checking installed packages...
  OK: cdp-sdk
  OK: python-dotenv
  OK: httpx
  OK: coinbase-agentkit
  OK: pytest
Checking environment configuration...
  OK: CDP_API_KEY_ID is set
  OK: CDP_API_KEY_SECRET is set
Checking CDP API connectivity...
  OK: CDP API connection successful
Core setup is valid.
```

## 8. Network Information

All exercises use **Base Sepolia**, a testnet for the Base network (built on Ethereum). No real funds are at risk.

| Property | Value |
|----------|-------|
| Network Name | Base Sepolia |
| Network ID (CDP) | `base-sepolia` |
| Chain ID | 84532 |
| Currency | ETH (testnet) |
| Block Explorer | [sepolia.basescan.org](https://sepolia.basescan.org/) |
| Faucet | Available via CDP SDK |

### Getting Testnet Funds

Test ETH is free and available through the CDP faucet:

```python
# Python
from cdp import CdpClient

async def get_test_funds():
    cdp = CdpClient()
    account = await cdp.evm.create_account()
    faucet_tx = await cdp.evm.request_faucet(
        address=account.address,
        network="base-sepolia"
    )
    print(f"Faucet tx: {faucet_tx}")
```

```typescript
// TypeScript
import { CdpClient } from "@coinbase/cdp-sdk";
import "dotenv/config";

const cdp = new CdpClient();
const account = await cdp.evm.createAccount();
const faucetTx = await cdp.evm.requestFaucet({
  address: account.address,
  network: "base-sepolia",
});
console.log("Faucet tx:", faucetTx);
```

> **Note:** Faucet requests are rate-limited. If you receive a rate limit error, wait a few minutes before trying again.

## Next Steps

Once your setup is verified:

1. Open [LEARNING_PATH.md](./LEARNING_PATH.md) to see the full curriculum
2. Start with `lessons/00-setup/README.md`
3. Complete the exercises in `exercises/python/00-setup/` and/or `exercises/typescript/00-setup/`

---

## Troubleshooting

### Virtual environment issues (Python)

```bash
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### Node modules issues (TypeScript)

```bash
rm -rf node_modules package-lock.json
npm install
```

### "Cannot find module" / import errors

```bash
# Python - make sure venv is active
source .venv/bin/activate
pip install -e ".[dev]"

# TypeScript - reinstall
npm install
```

### API key file format issues

The CDP API key file is a JSON file. Extract the correct values:
- `CDP_API_KEY_ID` corresponds to the key ID field
- `CDP_API_KEY_SECRET` corresponds to the private key or secret field

### Proxy or firewall issues

If behind a corporate proxy:
```bash
export HTTPS_PROXY=http://your-proxy:port
export HTTP_PROXY=http://your-proxy:port
```
