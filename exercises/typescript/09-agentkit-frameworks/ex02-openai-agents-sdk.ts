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
 *   npx tsx exercises/typescript/09-agentkit-frameworks/ex02-openai-agents-sdk.ts
 */

import "dotenv/config";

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
  // TODO: For each tool, create an OpenAI function definition:
  //   return tools.map((tool) => ({
  //     type: "function",
  //     function: {
  //       name: tool.name,
  //       description: tool.description,
  //       parameters: tool.schema ?? {},
  //     },
  //   }));
  return null;
}

async function setupOpenaiAgent(): Promise<Result | null> {
  // TODO: Import from @coinbase/agentkit:
  //   import { AgentKit, CdpWalletProvider } from "@coinbase/agentkit";
  // TODO: Create wallet provider:
  //   const walletProvider = await CdpWalletProvider.configureWithCdp({
  //     networkId: "base-sepolia",
  //   });
  // TODO: Create AgentKit instance:
  //   const agentKit = await AgentKit.from({ walletProvider });
  // TODO: Get tools:
  //   const tools = agentKit.getTools();
  // TODO: Convert to OpenAI format:
  //   const funcs = convertToolsToOpenaiFormat(tools);
  // TODO: Return { toolCount: tools.length, functions: funcs.map((f) => f.function.name) }
  return null;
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
