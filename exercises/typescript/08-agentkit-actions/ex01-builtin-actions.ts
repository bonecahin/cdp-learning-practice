/**
 * Exercise 01: Built-in Action Providers
 * Module: 08 - AgentKit Actions
 *
 * Objective:
 *   Explore and use AgentKit's built-in action providers beyond the default
 *   WalletActionProvider.
 *
 * Run:
 *   npx tsx exercises/typescript/08-agentkit-actions/ex01-builtin-actions.ts
 */

import "dotenv/config";

interface Result {
  providers: string[];
  allTools: string[];
}

async function exploreActionProviders(): Promise<Result | null> {
  // TODO: Import from @coinbase/agentkit:
  //   import {
  //     AgentKit,
  //     CdpWalletProvider,
  //     walletActionProvider,
  //   } from "@coinbase/agentkit";
  // TODO: Create wallet provider:
  //   const walletProvider = await CdpWalletProvider.configureWithCdp({
  //     networkId: "base-sepolia",
  //   });
  // TODO: Create AgentKit with explicit action providers:
  //   const agentKit = await AgentKit.from({
  //     walletProvider,
  //     actionProviders: [walletActionProvider()],
  //   });
  // TODO: Get and list all tools:
  //   const tools = agentKit.getTools();
  // TODO: Return { providers: ["walletActionProvider"], allTools: tools.map((t) => t.name) }
  return null;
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
