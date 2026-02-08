/**
 * Exercise 04: Gas Sponsorship with Smart Account Swaps
 * Module: 04 - Token Operations
 *
 * Objective:
 *   Execute a gasless swap using a smart account and paymaster.
 *
 * Run:
 *   npx tsx exercises/typescript/04-token-operations/ex04-gas-sponsorship.ts
 */

import "dotenv/config";

const WETH = "0x4200000000000000000000000000000000000006";
const USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e";

interface Result {
  smartAccountAddress: string;
  userOpHash: string;
  ownerAddress: string;
}

async function gaslessSwap(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Create an owner account and a smart account:
  //   const owner = await cdp.evm.createAccount()
  //   const smartAccount = await cdp.evm.createSmartAccount({ owner })
  // TODO: Fund the smart account
  // TODO: Execute a gasless swap:
  //   const result = await smartAccount.swap({
  //     network: "base-sepolia",
  //     fromToken: WETH,
  //     toToken: USDC,
  //     fromAmount: BigInt("100000000000000"),
  //     slippageBps: 100,
  //     paymasterUrl: "<your_paymaster_url>",  // requires a paymaster service
  //   })
  // TODO: Wait for the user operation:
  //   const receipt = await smartAccount.waitForUserOperation({ userOpHash: result.userOpHash })
  // TODO: return { smartAccountAddress: smartAccount.address,
  //                userOpHash: result.userOpHash, ownerAddress: owner.address }
  return null;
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
