/**
 * Exercise 01: AgentKit Setup
 * Module: 07 - AgentKit Fundamentals
 *
 * Objective:
 *   Initialize AgentKit with a wallet provider and explore the available tools.
 *
 * Run:
 *   npx tsx solutions/typescript/07-agentkit-fundamentals/ex01-agentkit-setup.ts
 */

import "dotenv/config";
import { AgentKit, CdpWalletProvider } from "@coinbase/agentkit";

interface Result {
  walletAddress: string;
  network: string;
  tools: string[];
}

async function setupAgentkit(): Promise<Result | null> {
  const walletProvider = await CdpWalletProvider.configureWithWallet({
    networkId: "base-sepolia",
  });

  const agentKit = await AgentKit.from({ walletProvider });

  const tools = agentKit.getActions();

  return {
    walletAddress: walletProvider.getAddress(),
    network: walletProvider.getNetwork().networkId ?? "unknown",
    tools: tools.map((t: any) => t.name),
  };
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await setupAgentkit();
  if (result) {
    console.log(`Wallet:  ${result.walletAddress}`);
    console.log(`Network: ${result.network}`);
    console.log(`\nAvailable Tools (${result.tools.length}):`);
    for (const name of result.tools) {
      console.log(`  - ${name}`);
    }
  } else {
    console.log("Exercise incomplete - implement setupAgentkit()");
  }
}

main().catch(console.error);
