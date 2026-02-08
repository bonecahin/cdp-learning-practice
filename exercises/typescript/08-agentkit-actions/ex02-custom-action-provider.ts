/**
 * Exercise 02: Custom Action Provider
 * Module: 08 - AgentKit Actions
 *
 * Objective:
 *   Create a custom action provider that extends AgentKit with your own tools.
 *
 * Run:
 *   npx tsx exercises/typescript/08-agentkit-actions/ex02-custom-action-provider.ts
 */

import "dotenv/config";

interface Result {
  customTools: string[];
  totalTools: number;
}

async function createCustomProvider(): Promise<Result | null> {
  // TODO: Import from @coinbase/agentkit:
  //   import {
  //     AgentKit,
  //     CdpWalletProvider,
  //     customActionProvider,
  //   } from "@coinbase/agentkit";
  //   import { z } from "zod";
  // TODO: Define a custom action provider using the factory function:
  //   const priceCheckerProvider = customActionProvider({
  //     name: "price_checker",
  //     description: "Check the current price of a token",
  //     schema: z.object({
  //       tokenSymbol: z.string().describe("The token symbol to check"),
  //     }),
  //     invoke: async (args) => {
  //       return `Price check requested for ${args.tokenSymbol}`;
  //     },
  //   });
  // TODO: Create wallet provider:
  //   const walletProvider = await CdpWalletProvider.configureWithCdp({
  //     networkId: "base-sepolia",
  //   });
  // TODO: Create AgentKit with your custom provider:
  //   const agentKit = await AgentKit.from({
  //     walletProvider,
  //     actionProviders: [priceCheckerProvider],
  //   });
  // TODO: Get tools and return info:
  //   const tools = agentKit.getTools();
  //   return {
  //     customTools: tools.map((t) => t.name),
  //     totalTools: tools.length,
  //   };
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await createCustomProvider();
  if (result) {
    console.log(`Custom Tools: ${JSON.stringify(result.customTools)}`);
    console.log(`Total Tools:  ${result.totalTools}`);
  } else {
    console.log("Exercise incomplete - implement createCustomProvider()");
  }
}

main().catch(console.error);
