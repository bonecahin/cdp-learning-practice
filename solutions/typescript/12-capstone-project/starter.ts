/**
 * Solution: Capstone Project Starter - Token Portfolio Tracker
 * Module: 12 - Capstone Project
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";

class CapstoneApp {
  name: string;
  accounts: any[] = [];

  constructor(name: string) {
    this.name = name;
    console.log(`Initializing ${this.name}`);
  }

  async setup(): Promise<void> {
    console.log("CDP client ready");
  }

  async run(): Promise<void> {
    const cdp = new CdpClient();

    // Module 02: Create accounts
    console.log("Creating portfolio accounts...");
    const account1 = await cdp.evm.createAccount();
    const account2 = await cdp.evm.createAccount();
    this.accounts = [account1, account2];

    // Module 03: Fund with testnet tokens
    console.log("Funding accounts from faucet...");
    await cdp.evm.requestFaucet({
      address: account1.address,
      network: "base-sepolia",
      token: "eth",
    });
    await cdp.evm.requestFaucet({
      address: account1.address,
      network: "base-sepolia",
      token: "usdc",
    });

    // Module 11: Query balances
    console.log("Querying portfolio balances...");
    for (const account of this.accounts) {
      const balances = await account.listTokenBalances({
        network: "base-sepolia",
      });
      console.log(`Account ${account.address.slice(0, 10)}...:`);
      for (const b of balances) {
        console.log(`  ${(b as any).token.symbol}: ${(b as any).amount}`);
      }
    }

    console.log("Portfolio tracking complete!");
  }

  async cleanup(): Promise<void> {
    console.log("Cleanup complete");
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
