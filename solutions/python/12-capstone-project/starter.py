"""Solution: Capstone Project Starter - Token Portfolio Tracker"""

import asyncio
import logging
from dotenv import load_dotenv
from cdp import CdpClient

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


class CapstoneApp:
    """Token Portfolio Tracker - demonstrates Accounts, Data API, and Transfers."""

    def __init__(self, name: str):
        self.name = name
        self.accounts = []
        logger.info(f"Initializing {self.name}")

    async def setup(self):
        """Initialize CDP client and create demo accounts."""
        logger.info("CDP client initialized")

    async def run(self):
        """Execute the portfolio tracking workflow."""
        async with CdpClient() as cdp:
            # Module 02: Create accounts
            logger.info("Creating portfolio accounts...")
            account1 = await cdp.evm.create_account(name="Portfolio-Main")
            account2 = await cdp.evm.create_account(name="Portfolio-Trading")
            self.accounts = [account1, account2]

            # Module 03: Fund with testnet tokens
            logger.info("Funding accounts from faucet...")
            await cdp.evm.request_faucet(
                address=account1.address, network="base-sepolia", token="eth"
            )
            await cdp.evm.request_faucet(
                address=account1.address, network="base-sepolia", token="usdc"
            )

            # Module 11: Query balances
            logger.info("Querying portfolio balances...")
            for account in self.accounts:
                balances = await account.list_token_balances(network="base-sepolia")
                logger.info(f"Account {account.address[:10]}...:")
                for b in balances:
                    logger.info(f"  {b.token.symbol}: {b.amount}")

            logger.info("Portfolio tracking complete!")

    async def cleanup(self):
        """Clean up resources."""
        logger.info("Cleanup complete")


async def main():
    app = CapstoneApp("Token Portfolio Tracker")
    try:
        await app.setup()
        await app.run()
    except Exception as e:
        logger.error(f"Application error: {e}")
        raise
    finally:
        await app.cleanup()


if __name__ == "__main__":
    asyncio.run(main())
