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
 *   npx tsx solutions/typescript/09-agentkit-frameworks/ex01-langchain-agent.ts
 */

import "dotenv/config";
import { AgentKit, CdpWalletProvider } from "@coinbase/agentkit";
import { getLangChainTools } from "@coinbase/agentkit-langchain";
import { ChatOpenAI } from "@langchain/openai";
import { createReactAgent } from "@langchain/langgraph/prebuilt";

async function buildLangchainAgent(): Promise<any | null> {
  const walletProvider = await CdpWalletProvider.configureWithWallet({
    networkId: "base-sepolia",
  });

  const agentKit = await AgentKit.from({ walletProvider });
  const tools = await getLangChainTools(agentKit);

  const llm = new ChatOpenAI({ model: "gpt-4o-mini" });
  const agent = createReactAgent({ llm, tools });

  return agent;
}

async function chatWithAgent(agent: any, message: string): Promise<string | null> {
  const result = await agent.invoke({ messages: [{ role: "user", content: message }] });
  return result.messages[result.messages.length - 1].content;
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
