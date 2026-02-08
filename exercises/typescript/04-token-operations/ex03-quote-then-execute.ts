/**
 * Exercise 03: Quote-Then-Execute Swap
 * Module: 04 - Token Operations
 *
 * Objective:
 *   Get a swap quote, inspect it, then execute only if conditions are met.
 *
 * Run:
 *   npx tsx exercises/typescript/04-token-operations/ex03-quote-then-execute.ts
 */

import "dotenv/config";

const WETH = "0x4200000000000000000000000000000000000006";
const USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e";

interface Result {
  liquidityAvailable: boolean;
  expectedOutput: string;
  executed: boolean;
  txHash?: string;
}

async function quoteAndExecute(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Get or create a funded account
  // TODO: Get a quote:
  //   const quote = await account.quoteSwap({
  //     fromToken: WETH,
  //     toToken: USDC,
  //     fromAmount: BigInt("100000000000000"),  // 0.0001 WETH
  //     network: "base-sepolia",
  //     slippageBps: 100,
  //   })
  // TODO: Inspect the quote:
  //   - Check quote.liquidityAvailable
  //   - Check quote.toAmount (expected output in USDC units)
  // TODO: Execute only if liquidity is available:
  //   const { transactionHash } = await quote.execute()
  // TODO: return { liquidityAvailable: quote.liquidityAvailable,
  //                expectedOutput: quote.toAmount,
  //                executed: true, txHash: transactionHash }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await quoteAndExecute();
  if (result) {
    console.log(`Liquidity:  ${result.liquidityAvailable}`);
    console.log(`Expected:   ${result.expectedOutput} USDC`);
    console.log(`Executed:   ${result.executed}`);
    if (result.txHash) {
      console.log(`TX Hash:    ${result.txHash}`);
    }
  } else {
    console.log("Exercise incomplete - implement quoteAndExecute()");
  }
}

main().catch(console.error);
