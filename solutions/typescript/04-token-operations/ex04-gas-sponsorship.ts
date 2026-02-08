/**
 * Exercise 04: Gas Sponsorship with Smart Account Swaps
 * Module: 04 - Token Operations
 *
 * Objective:
 *   Execute a gasless swap using a smart account and paymaster.
 *
 * Run:
 *   npx tsx solutions/typescript/04-token-operations/ex04-gas-sponsorship.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";

const WETH = "0x4200000000000000000000000000000000000006";
const USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e";

interface Result {
  smartAccountAddress: string;
  userOpHash: string;
  ownerAddress: string;
}

async function gaslessSwap(): Promise<Result | null> {
  const cdp = new CdpClient();
  const owner = await cdp.evm.createAccount();
  const smartAccount = await cdp.evm.createSmartAccount({ owner });

  // Fund the smart account
  await cdp.evm.requestFaucet({
    address: smartAccount.address,
    network: "base-sepolia",
    token: "eth",
  });

  // Execute a gasless swap via smart account
  // Note: paymasterUrl is required for true gasless operation,
  // but the smart account itself handles user operations
  const result = await smartAccount.swap({
    network: "base",
    fromToken: WETH,
    toToken: USDC,
    fromAmount: BigInt("100000000000000"),
    slippageBps: 100,
  });

  return {
    smartAccountAddress: smartAccount.address,
    userOpHash: result.userOpHash,
    ownerAddress: owner.address,
  };
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await gaslessSwap();
  if (result) {
    console.log(`Owner:         ${result.ownerAddress}`);
    console.log(`Smart Account: ${result.smartAccountAddress}`);
    console.log(`User Op Hash:  ${result.userOpHash}`);
  } else {
    console.log("Exercise incomplete - implement gaslessSwap()");
  }
}

main().catch(console.error);
