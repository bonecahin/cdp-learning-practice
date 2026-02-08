/**
 * Exercise 01: LangChain Agent
 * Module: 09 - AgentKit Frameworks
 *
 * Objective:
 *   Build a conversational AI agent using AgentKit + LangChain + LangGraph.
 *   The agent can interact with blockchain through natural language.
 *
 * Prerequisites:
 *   - OPENAI_API_KEY set in your .env file
 *
 * Run:
 *   npx tsx exercises/typescript/09-agentkit-frameworks/ex01-langchain-agent.ts
 */

import "dotenv/config";

async function buildLangchainAgent(): Promise<any | null> {
  // TODO: Import from @coinbase/agentkit:
  //   import { AgentKit, CdpWalletProvider } from "@coinbase/agentkit";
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
  // TODO: Create AgentKit and get LangChain-compatible tools:
  //   const agentKit = await AgentKit.from({ walletProvider });
  //   const tools = getLangChainTools(agentKit);
  // TODO: Create the LLM:
  //   const llm = new ChatOpenAI({ model: "gpt-4o-mini" });
  // TODO: Create the agent:
  //   const agent = createReactAgent({ llm, tools });
  // TODO: Return the agent
  return null;
}

async function chatWithAgent(agent: any, message: string): Promise<string | null> {
  // TODO: Invoke the agent:
  //   const result = await agent.invoke({ messages: [{ role: "user", content: message }] });
  // TODO: Extract and return the last message content:
  //   return result.messages[result.messages.length - 1].content;
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const agent = await buildLangchainAgent();
  if (agent) {
    console.log("Agent ready! Sending test message...");
    const response = await chatWithAgent(agent, "What is my wallet address and ETH balance?");
    if (response) {
      console.log(`\nAgent response:\n${response}`);
    } else {
      console.log("chatWithAgent() not implemented");
    }
  } else {
    console.log("Exercise incomplete - implement buildLangchainAgent()");
  }
}

main().catch(console.error);
