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
 *   npx tsx exercises/typescript/08-agentkit-actions/ex03-multi-action-agent.ts
 */

import "dotenv/config";

interface Result {
  toolCount: number;
  tools: string[];
}

async function createMultiActionAgent(): Promise<Result | null> {
  // TODO: Import from @coinbase/agentkit:
  //   import {
  //     AgentKit,
  //     CdpWalletProvider,
  //     walletActionProvider,
  //     cdpApiActionProvider,
  //     pythActionProvider,
  //   } from "@coinbase/agentkit";
  // TODO: Import from @coinbase/agentkit-langchain:
  //   import { getLangChainTools } from "@coinbase/agentkit-langchain";
  // TODO: Import from @langchain/openai:
  //   import { ChatOpenAI } from "@langchain/openai";
  // TODO: Import from @langchain/langgraph/prebuilt:
  //   import { createReactAgent } from "@langchain/langgraph/prebuilt";
  // TODO: Create wallet provider:
  //   const walletProvider = await CdpWalletProvider.configureWithCdp({
  //     networkId: "base-sepolia",
  //   });
  // TODO: Create AgentKit with multiple action providers:
  //   const agentKit = await AgentKit.from({
  //     walletProvider,
  //     actionProviders: [
  //       walletActionProvider(),
  //       cdpApiActionProvider({ cdpApiKeyName: process.env.CDP_API_KEY_ID, cdpApiKeyPrivate: process.env.CDP_API_KEY_SECRET }),
  //       pythActionProvider(),
  //     ],
  //   });
  // TODO: Get LangChain-compatible tools:
  //   const tools = getLangChainTools(agentKit);
  // TODO: Create the LLM and agent:
  //   const llm = new ChatOpenAI({ model: "gpt-4o-mini" });
  //   const agent = createReactAgent({ llm, tools });
  // TODO: Return { toolCount: tools.length, tools: tools.map((t) => t.name) }
  return null;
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
