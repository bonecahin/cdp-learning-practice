/**
 * Capstone Project: Build a CDP-Powered Application
 * Module: 12 - Capstone Project
 *
 * Objective:
 *   Combine knowledge from 3+ modules to build a complete application.
 *
 * Suggested Projects:
 *   1. AI Treasury Agent - AgentKit agent that manages a treasury wallet
 *   2. Token Portfolio Tracker - Multi-wallet balance tracking and reporting
 *   3. Micropayments API - x402-powered API with auto-paying client
 *   4. DeFi Agent - AI agent for checking prices and executing swaps
 *
 * Instructions:
 *   1. Choose a project idea (or create your own)
 *   2. Implement the core functionality below
 *   3. Add error handling and logging
 *   4. Write at least one test in tests/test-12-capstone.ts
 *
 * Run:
 *   npx tsx exercises/typescript/12-capstone-project/starter.ts
 *
 * Docs:
 *   See lessons/12-capstone-project/README.md for detailed guidance.
 */

import "dotenv/config";

class CapstoneApp {
  name: string;

  constructor(name: string) {
    this.name = name;
    console.log(`[INFO] Initializing ${this.name}`);
  }

  async setup(): Promise<void> {
    /**
     * Initialize CDP client and any required resources.
     *
     * TODO: Set up your CDP client, accounts, and any other resources.
     */
    // TODO: Import CdpClient from @coinbase/cdp-sdk:
    //   import { CdpClient } from "@coinbase/cdp-sdk";
    // TODO: Initialize CdpClient:
    //   this.cdp = new CdpClient();
    // TODO: Create or load accounts
    // TODO: Set up any additional resources (AgentKit, webhooks, etc.)
  }

  async run(): Promise<void> {
    /**
     * Execute the main application logic.
     *
     * TODO: Implement your project's core functionality.
     */
    // TODO: Implement the main workflow
    // This should demonstrate at least 3 CDP modules
  }

  async cleanup(): Promise<void> {
    /**
     * Clean up resources.
     *
     * TODO: Close any open connections or resources.
     */
  }
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const app = new CapstoneApp("My CDP Project");
  try {
    await app.setup();
    await app.run();
  } catch (error) {
    console.error(`[ERROR] Application error: ${error}`);
    throw error;
  } finally {
    await app.cleanup();
  }
}

main().catch(console.error);
