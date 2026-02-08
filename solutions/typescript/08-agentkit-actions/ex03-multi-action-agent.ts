/**
 * Exercise 03: Multi-Action Agent
 * Module: 08 - AgentKit Actions
 *
 * Objective:
 *   Build an agent with multiple action providers that can perform diverse tasks.
 *
 * Prerequisites:
 *   - OPENAI_API_KEY set in your .env file
 *
 * Run:
 *   npx tsx solutions/typescript/08-agentkit-actions/ex03-multi-action-agent.ts
 */

import "dotenv/config";
import {
  AgentKit,
  CdpWalletProvider,
  walletActionProvider,
  cdpApiActionProvider,
  pythActionProvider,
} from "@coinbase/agentkit";
import { getLangChainTools } from "@coinbase/agentkit-langchain";
import { ChatOpenAI } from "@langchain/openai";
import { createReactAgent } from "@langchain/langgraph/prebuilt";

interface Result {
  toolCount: number;
  tools: string[];
}

async function createMultiActionAgent(): Promise<Result | null> {
  const walletProvider = await CdpWalletProvider.configureWithWallet({
    networkId: "base-sepolia",
  });

  const agentKit = await AgentKit.from({
    walletProvider,
    actionProviders: [
      walletActionProvider(),
      cdpApiActionProvider({
        apiKeyName: process.env.CDP_API_KEY_ID,
        apiKeyPrivateKey: process.env.CDP_API_KEY_SECRET,
      }),
      pythActionProvider(),
    ],
  });

  const tools = await getLangChainTools(agentKit);

  const llm = new ChatOpenAI({ model: "gpt-4o-mini" });
  const agent = createReactAgent({ llm, tools });

  return { toolCount: tools.length, tools: tools.map((t: any) => t.name) };
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await createMultiActionAgent();
  if (result) {
    console.log(`Multi-action agent created with ${result.toolCount} tools:`);
    for (const name of result.tools) {
      console.log(`  - ${name}`);
    }
  } else {
    console.log("Exercise incomplete - implement createMultiActionAgent()");
    console.log("Note: Requires OPENAI_API_KEY environment variable");
  }
}

main().catch(console.error);
