/**
 * Exercise 01: AgentKit Setup
 * Module: 07 - AgentKit Fundamentals
 *
 * Objective:
 *   Initialize AgentKit with a wallet provider and explore the available tools.
 *
 * Run:
 *   npx tsx exercises/typescript/07-agentkit-fundamentals/ex01-agentkit-setup.ts
 */

import "dotenv/config";

interface Result {
  walletAddress: string;
  network: string;
  tools: string[];
}

async function setupAgentkit(): Promise<Result | null> {
  // TODO: Import from @coinbase/agentkit:
  //   import { AgentKit, CdpWalletProvider } from "@coinbase/agentkit";
  // TODO: Create a wallet provider:
  //   const walletProvider = await CdpWalletProvider.configureWithCdp({
  //     networkId: "base-sepolia",
  //   });
  // TODO: Create AgentKit instance:
  //   const agentKit = await AgentKit.from({ walletProvider });
  // TODO: Get available tools:
  //   const tools = agentKit.getTools();
  // TODO: Return {
  //   walletAddress: walletProvider.getAddress(),
  //   network: walletProvider.getNetwork().networkId,
  //   tools: tools.map((t) => t.name),
  // }
  return null;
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
