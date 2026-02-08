/**
 * Exercise 02: Token Swap (All-in-One)
 * Module: 04 - Token Operations
 *
 * Objective:
 *   Execute an all-in-one token swap using the CDP SDK.
 *   Swap WETH to USDC on Base Sepolia.
 *
 * Run:
 *   npx tsx exercises/typescript/04-token-operations/ex02-token-swap.ts
 */

import "dotenv/config";

// Token addresses on Base Sepolia
const WETH = "0x4200000000000000000000000000000000000006";
const USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e";

interface Result {
  txHash: string;
  fromToken: string;
  toToken: string;
  fromAmount: string;
}

async function executeSwap(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Create/get account and ensure it has WETH
  // TODO: Execute swap:
  //   const { transactionHash } = await account.swap({
  //     network: "base-sepolia",
  //     fromToken: WETH,
  //     toToken: USDC,
  //     fromAmount: BigInt("100000000000000"),  // 0.0001 WETH
  //     slippageBps: 100,  // 1% slippage
  //   })
  // TODO: return { txHash: transactionHash, fromToken: "WETH",
  //                toToken: "USDC", fromAmount: "0.0001" }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await executeSwap();
  if (result) {
    console.log(`Swap: ${result.fromAmount} ${result.fromToken} -> ${result.toToken}`);
    console.log(`TX:   ${result.txHash}`);
  } else {
    console.log("Exercise incomplete - implement executeSwap()");
  }
}

main().catch(console.error);
