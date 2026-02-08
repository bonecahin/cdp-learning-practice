"""
Capstone Project: Build a CDP-Powered Application
Module: 12 - Capstone Project
Difficulty: Advanced

Objective:
    Combine knowledge from 3+ modules to build a complete application.

Suggested Projects:
    1. AI Treasury Agent - AgentKit agent that manages a treasury wallet
    2. Token Portfolio Tracker - Multi-wallet balance tracking and reporting
    3. Micropayments API - x402-powered API with auto-paying client
    4. DeFi Agent - AI agent for checking prices and executing swaps

Instructions:
    1. Choose a project idea (or create your own)
    2. Implement the core functionality below
    3. Add error handling and logging
    4. Write at least one test in tests/test_12_capstone.py

Docs:
    See lessons/12-capstone-project/README.md for detailed guidance.
"""

import asyncio
import logging
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


class CapstoneApp:
    """Base class for your capstone project."""

    def __init__(self, name: str):
        self.name = name
        logger.info(f"Initializing {self.name}")

    async def setup(self):
        """Initialize CDP client and any required resources.

        TODO: Set up your CDP client, accounts, and any other resources.
        """
        # TODO: Initialize CdpClient
        # TODO: Create or load accounts
        # TODO: Set up any additional resources (AgentKit, webhooks, etc.)
        pass

    async def run(self):
        """Execute the main application logic.

        TODO: Implement your project's core functionality.
        """
        # TODO: Implement the main workflow
        # This should demonstrate at least 3 CDP modules
        pass

    async def cleanup(self):
        """Clean up resources.

        TODO: Close any open connections or resources.
        """
        pass


# --- DO NOT MODIFY BELOW ---
async def main():
    app = CapstoneApp("My CDP Project")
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
