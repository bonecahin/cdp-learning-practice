/**
 * Exercise 03: Quote-Then-Execute Swap
 * Module: 04 - Token Operations
 *
 * Objective:
 *   Get a swap quote, inspect it, then execute only if conditions are met.
 *
 * Run:
 *   npx tsx solutions/typescript/04-token-operations/ex03-quote-then-execute.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";

const WETH = "0x4200000000000000000000000000000000000006";
const USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e";

interface Result {
  liquidityAvailable: boolean;
  expectedOutput: string;
  executed: boolean;
  txHash?: string;
}

async function quoteAndExecute(): Promise<Result | null> {
  const cdp = new CdpClient();
  const account = await cdp.evm.createAccount();

  await cdp.evm.requestFaucet({ address: account.address, network: "base-sepolia", token: "eth" });

  const quote = await account.quoteSwap({
    fromToken: WETH,
    toToken: USDC,
    fromAmount: BigInt("100000000000000"), // 0.0001 WETH
    network: "base",
    slippageBps: 100,
  });

  if (quote.liquidityAvailable) {
    const { transactionHash } = await quote.execute();
    return {
      liquidityAvailable: quote.liquidityAvailable,
      expectedOutput: String(quote.toAmount),
      executed: true,
      txHash: transactionHash,
    };
  }

  return {
    liquidityAvailable: quote.liquidityAvailable,
    expectedOutput: "0",
    executed: false,
  };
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
