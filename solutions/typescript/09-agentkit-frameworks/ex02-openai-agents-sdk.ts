/**
 * Exercise 02: OpenAI Agents SDK Integration
 * Module: 09 - AgentKit Frameworks
 *
 * Objective:
 *   Adapt AgentKit tools for use with OpenAI's function calling interface.
 *
 * Prerequisites:
 *   - OPENAI_API_KEY set in your .env file
 *
 * Run:
 *   npx tsx solutions/typescript/09-agentkit-frameworks/ex02-openai-agents-sdk.ts
 */

import "dotenv/config";
import { AgentKit, CdpWalletProvider } from "@coinbase/agentkit";

interface FunctionDef {
  type: string;
  function: {
    name: string;
    description: string;
    parameters: Record<string, unknown>;
  };
}

interface Result {
  toolCount: number;
  functions: string[];
}

function convertToolsToOpenaiFormat(tools: any[]): FunctionDef[] | null {
  return tools.map((tool) => ({
    type: "function",
    function: {
      name: tool.name,
      description: tool.description,
      parameters: tool.schema ?? {},
    },
  }));
}

async function setupOpenaiAgent(): Promise<Result | null> {
  const walletProvider = await CdpWalletProvider.configureWithWallet({
    networkId: "base-sepolia",
  });

  const agentKit = await AgentKit.from({ walletProvider });

  const tools = agentKit.getActions();

  const funcs = convertToolsToOpenaiFormat(tools);

  return {
    toolCount: tools.length,
    functions: funcs!.map((f) => f.function.name),
  };
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await setupOpenaiAgent();
  if (result) {
    console.log(`OpenAI agent configured with ${result.toolCount} functions:`);
    for (const name of result.functions) {
      console.log(`  - ${name}`);
    }
  } else {
    console.log("Exercise incomplete - implement setupOpenaiAgent()");
  }
}

main().catch(console.error);
