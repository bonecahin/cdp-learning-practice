/**
 * Exercise 01: Built-in Action Providers
 * Module: 08 - AgentKit Actions
 *
 * Objective:
 *   Explore and use AgentKit's built-in action providers beyond the default
 *   WalletActionProvider.
 *
 * Run:
 *   npx tsx solutions/typescript/08-agentkit-actions/ex01-builtin-actions.ts
 */

import "dotenv/config";
import {
  AgentKit,
  CdpWalletProvider,
  walletActionProvider,
} from "@coinbase/agentkit";

interface Result {
  providers: string[];
  allTools: string[];
}

async function exploreActionProviders(): Promise<Result | null> {
  const walletProvider = await CdpWalletProvider.configureWithWallet({
    networkId: "base-sepolia",
  });

  const agentKit = await AgentKit.from({
    walletProvider,
    actionProviders: [walletActionProvider()],
  });

  const tools = agentKit.getActions();

  return {
    providers: ["walletActionProvider"],
    allTools: tools.map((t: any) => t.name),
  };
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await exploreActionProviders();
  if (result) {
    console.log(`Action Providers: ${JSON.stringify(result.providers)}`);
    console.log(`\nAll Available Tools (${result.allTools.length}):`);
    for (const name of result.allTools) {
      console.log(`  - ${name}`);
    }
  } else {
    console.log("Exercise incomplete - implement exploreActionProviders()");
  }
}

main().catch(console.error);
