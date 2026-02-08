/**
 * Exercise 03: Basic Agent
 * Module: 07 - AgentKit Fundamentals
 *
 * Objective:
 *   Build a minimal agent that uses AgentKit tools to inspect
 *   wallet details and check balances -- without an LLM.
 *
 * Run:
 *   npx tsx solutions/typescript/07-agentkit-fundamentals/ex03-basic-agent.ts
 */

import "dotenv/config";
import { AgentKit, CdpWalletProvider } from "@coinbase/agentkit";

interface Result {
  walletDetails: string;
  balance: string;
}

async function runBasicAgent(): Promise<Result | null> {
  const walletProvider = await CdpWalletProvider.configureWithWallet({
    networkId: "base-sepolia",
  });

  const agentKit = await AgentKit.from({ walletProvider });

  const tools = agentKit.getActions();

  const walletTool = tools.find((t: any) => t.name === "get_wallet_details");
  const walletDetails = await walletTool!.invoke({});

  const balanceTool = tools.find((t: any) => t.name === "get_balance");
  const balance = await balanceTool!.invoke({ assetId: "eth" });

  return { walletDetails, balance };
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
