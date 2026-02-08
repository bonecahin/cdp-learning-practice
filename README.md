# CDP Learning Platform

A hands-on, project-based learning platform for the **Coinbase Developer Platform (CDP)**. Designed for advanced developers, this platform provides 13 structured modules covering wallet management, transactions, token operations, smart accounts, staking, AI-powered agents, payments, and data APIs.

Every exercise is available in **both Python and TypeScript**, so you can work in your preferred language or learn both side-by-side.

**Languages:** Python 3.10+ and TypeScript (Node.js 22+)
**SDKs:** `cdp-sdk` (Python v1.39.1+) and `@coinbase/cdp-sdk` (TypeScript v1.40.1+)

## Prerequisites

- **Python** >= 3.10
- **Node.js** >= 22
- **npm** >= 9
- **Git**
- A **CDP Portal** account with API credentials
- VS Code (recommended)

## Quick Start (5 Minutes)

```bash
# 1. Clone the repository
git clone https://github.com/bonecahin/cdp-learning-practice.git && cd cdp-learning-practice

# 2. Run the setup script (installs both Python and Node.js dependencies)
bash setup/install.sh

# 3. Add your API credentials
# Edit .env with your CDP API key, wallet secret, and (optionally) OpenAI key
nano .env

# 4. Verify your setup
python setup/verify.py     # Python environment
npx tsx setup/verify.ts    # TypeScript environment

# 5. Start learning
# Open lessons/00-setup/README.md and follow the instructions
```

> See [SETUP_GUIDE.md](./SETUP_GUIDE.md) for detailed instructions including CDP Portal account creation and API key generation.

## Learning Path Overview

The platform has 13 progressive modules. Each builds on the previous one. See [LEARNING_PATH.md](./LEARNING_PATH.md) for the full roadmap with prerequisites and track options.

| # | Module | Exercises | Topics |
|---|--------|-----------|--------|
| 00 | Setup & Verification | 2 | Install SDKs, configure API keys, verify connectivity |
| 01 | SDK Fundamentals | 3 | Client configuration, auth patterns, error handling, async |
| 02 | Accounts & Wallets | 4 | EVM accounts, Solana accounts, import/export, policies |
| 03 | Transactions & Transfers | 4 | Faucet, ETH transfers, token transfers, batch ops |
| 04 | Token Operations | 4 | Balances, swaps, quote-then-execute, gas sponsorship |
| 05 | Smart Accounts | 3 | Account abstraction, user operations, batch calls |
| 06 | Staking | 3 | Staking context, stake ETH, rewards tracking |
| 07 | AgentKit Fundamentals | 3 | AgentKit config, wallet providers, basic agent |
| 08 | AgentKit Actions | 3 | Built-in actions, custom action providers, multi-action |
| 09 | AgentKit Frameworks | 2 | LangChain, OpenAI Agents SDK (Python) / Vercel AI SDK (TS) |
| 10 | Payments & Onramp | 3 | Onramp URLs, x402 server/client |
| 11 | Data API & Webhooks | 3 | Balance queries, tx history, webhook setup |
| 12 | Capstone Project | 1 | Build a complete CDP-powered application |

**38 exercises per language, 76 total.**

### Track Options

Not every module is needed for every goal:

- **DeFi Track:** 00 → 01 → 02 → 03 → 04 → 05 → 06
- **AI Agent Track:** 00 → 01 → 02 → 07 → 08 → 09
- **Payments Track:** 00 → 01 → 02 → 03 → 10
- **Full Track:** All modules in order

All tracks are available in Python, TypeScript, or both.

## Project Structure

```
cdp/
├── lessons/              # Lesson content (markdown, language-agnostic)
│   ├── 00-setup/
│   ├── 01-sdk-fundamentals/
│   ├── ...
│   └── 12-capstone-project/
├── exercises/
│   ├── python/           # Python exercises (snake_case)
│   └── typescript/       # TypeScript exercises (kebab-case)
├── solutions/
│   ├── python/           # Python reference solutions
│   └── typescript/       # TypeScript reference solutions
├── tests/
│   ├── python/           # pytest tests
│   └── typescript/       # Vitest tests
├── lib/
│   ├── python/           # Shared Python utilities
│   └── typescript/       # Shared TypeScript utilities
├── setup/                # Setup script, verification, .env.example
├── .vscode/              # VS Code configuration
├── pyproject.toml        # Python dependencies
├── package.json          # TypeScript dependencies
└── tsconfig.json         # TypeScript compiler config
```

## How to Run Exercises

**Read the lesson first** (in `lessons/`), then complete the exercise in your preferred language.

### Python

```bash
# Run an exercise
python exercises/python/02-accounts-and-wallets/ex01_create_evm_account.py

# Run tests for a module
pytest tests/python/02-accounts-and-wallets/ -v

# Run all Python tests
pytest tests/python/ -v

# Skip slow tests (real API calls)
pytest tests/python/ -m "not slow"
```

### TypeScript

```bash
# Run an exercise
npx tsx exercises/typescript/02-accounts-and-wallets/ex01-create-evm-account.ts

# Run tests for a module
npx vitest run tests/typescript/02-accounts-and-wallets/

# Run all TypeScript tests
npx vitest run

# Watch mode
npx vitest
```

## How to Verify Your Work

1. Read the lesson in `lessons/XX-module/README.md`
2. Open the exercise file in `exercises/python/` or `exercises/typescript/`
3. Follow the TODO comments to implement the functions
4. Run the exercise directly to see it in action
5. Run the tests to verify correctness
6. Compare with `solutions/` if you get stuck

## Troubleshooting

### "CDP API key not found" or authentication errors

- Ensure `.env` exists and contains valid credentials
- Verify your API key hasn't expired in the [CDP Portal](https://portal.cdp.coinbase.com/)
- API key secrets are only shown once at creation time

### "Insufficient funds" errors

Use the CDP faucet to request test ETH:

```python
# Python
faucet_tx = await cdp.evm.request_faucet(address=account.address, network="base-sepolia")
```

```typescript
// TypeScript
const faucetTx = await cdp.evm.requestFaucet({ address: account.address, network: "base-sepolia" });
```

Faucet requests are rate-limited. Wait a few minutes between requests.

### Transaction stuck or pending

- Check the transaction on the [Base Sepolia Explorer](https://sepolia.basescan.org/)
- Testnet transactions can sometimes be slow. Wait 30-60 seconds.

### Module tests failing

- Make sure you completed all TODO items in the exercise
- Check that `.env` has all required variables (compare with `setup/.env.example`)
- Run `python setup/verify.py` or `npx tsx setup/verify.ts` to check your environment

### Python issues

- Ensure Python >= 3.10: `python --version`
- Activate the virtual environment: `source .venv/bin/activate`
- Reinstall dependencies: `pip install -e ".[dev]"`
- The CDP SDK is async-first; use `async/await` properly

### TypeScript issues

- Ensure Node.js >= 22: `node --version`
- Reinstall dependencies: `npm install`
- Run with `npx tsx` (not `ts-node`)

### AgentKit modules (07-09) not working

- Requires an `OPENAI_API_KEY` in your `.env` file
- Python: `pip install coinbase-agentkit coinbase-agentkit-langchain`
- TypeScript: `npm install @coinbase/agentkit @coinbase/agentkit-langchain`

## CDP Documentation & Resources

- [CDP Documentation](https://docs.cdp.coinbase.com/)
- [CDP Portal](https://portal.cdp.coinbase.com/) - Manage API keys and projects
- [CDP Python SDK (PyPI)](https://pypi.org/project/cdp-sdk/) - v1.39.1
- [CDP TypeScript SDK (npm)](https://www.npmjs.com/package/@coinbase/cdp-sdk) - v1.40.1
- [AgentKit Documentation](https://docs.cdp.coinbase.com/agent-kit/welcome)
- [Server Wallet v2 Guide](https://docs.cdp.coinbase.com/server-wallets/v2/introduction/welcome)
- [CDP Quickstart](https://docs.cdp.coinbase.com/get-started/quickstart)
- [Base Sepolia Faucet](https://docs.cdp.coinbase.com/faucets/introduction/welcome)

## License

MIT
