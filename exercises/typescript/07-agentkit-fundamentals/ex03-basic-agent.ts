/**
 * Exercise 03: Basic Agent
 * Module: 07 - AgentKit Fundamentals
 *
 * Objective:
 *   Build a minimal agent that uses AgentKit tools to inspect
 *   wallet details and check balances -- without an LLM.
 *
 * Run:
 *   npx tsx exercises/typescript/07-agentkit-fundamentals/ex03-basic-agent.ts
 */

import "dotenv/config";

interface Result {
  walletDetails: string;
  balance: string;
}

async function runBasicAgent(): Promise<Result | null> {
  // TODO: Import from @coinbase/agentkit:
  //   import { AgentKit, CdpWalletProvider } from "@coinbase/agentkit";
  // TODO: Create a wallet provider with defaults:
  //   const walletProvider = await CdpWalletProvider.configureWithCdp({
  //     networkId: "base-sepolia",
  //   });
  // TODO: Create AgentKit:
  //   const agentKit = await AgentKit.from({ walletProvider });
  // TODO: Get tools:
  //   const tools = agentKit.getTools();
  // TODO: Find and invoke the get_wallet_details tool:
  //   const walletTool = tools.find((t) => t.name === "get_wallet_details");
  //   const walletDetails = await walletTool.func({});
  // TODO: Find and invoke the get_balance tool:
  //   const balanceTool = tools.find((t) => t.name === "get_balance");
  //   const balance = await balanceTool.func({ assetId: "eth" });
  // TODO: Return { walletDetails, balance }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await runBasicAgent();
  if (result) {
    console.log("Agent Wallet Details:");
    console.log(`  ${result.walletDetails}`);
    console.log("\nETH Balance:");
    console.log(`  ${result.balance}`);
  } else {
    console.log("Exercise incomplete - implement runBasicAgent()");
  }
}

main().catch(console.error);
