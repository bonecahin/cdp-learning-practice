/**
 * Exercise 02: Custom Action Provider
 * Module: 08 - AgentKit Actions
 *
 * Objective:
 *   Create a custom action provider that extends AgentKit with your own tools.
 *
 * Run:
 *   npx tsx solutions/typescript/08-agentkit-actions/ex02-custom-action-provider.ts
 */

import "dotenv/config";
import {
  AgentKit,
  CdpWalletProvider,
  customActionProvider,
} from "@coinbase/agentkit";
import { z } from "zod";

interface Result {
  customTools: string[];
  totalTools: number;
}

async function createCustomProvider(): Promise<Result | null> {
  const priceCheckerProvider = customActionProvider({
    name: "price_checker",
    description: "Check the current price of a token",
    schema: z.object({
      tokenSymbol: z.string().describe("The token symbol to check"),
    }),
    invoke: async (args: { tokenSymbol: string }) => {
      return `Price check requested for ${args.tokenSymbol}`;
    },
  });

  const walletProvider = await CdpWalletProvider.configureWithWallet({
    networkId: "base-sepolia",
  });

  const agentKit = await AgentKit.from({
    walletProvider,
    actionProviders: [priceCheckerProvider],
  });

  const tools = agentKit.getActions();

  return {
    customTools: tools.map((t: any) => t.name),
    totalTools: tools.length,
  };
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
