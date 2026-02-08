/**
 * Exercise 03: Batch Calls
 * Module: 05 - Smart Accounts
 *
 * Objective:
 *   Batch multiple calls into a single user operation.
 *   This is a key advantage of smart accounts over EOAs.
 *
 * Run:
 *   npx tsx exercises/typescript/05-smart-accounts/ex03-batch-calls.ts
 */

import "dotenv/config";

interface Result {
  smartAccount: string;
  userOpHash: string;
  numCalls: number;
}

async function batchUserOperations(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: import { parseEther } from "viem"
  // TODO: const cdp = new CdpClient()
  // TODO: Create owner + smart account, fund it
  // TODO: Create multiple calls (e.g., two zero-value calls to different addresses):
  //   const calls = [
  //     { to: "0x0000000000000000000000000000000000000001", value: parseEther("0"), data: "0x" as const },
  //     { to: "0x0000000000000000000000000000000000000002", value: parseEther("0"), data: "0x" as const },
  //   ];
  // TODO: Send as single user operation:
  //   const userOp = await cdp.evm.sendUserOperation({
  //     smartAccount, network: "base-sepolia", calls,
  //   })
  // TODO: return { smartAccount: smartAccount.address,
  //                userOpHash: userOp.userOpHash, numCalls: calls.length }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await batchUserOperations();
  if (result) {
    console.log(`Smart Account: ${result.smartAccount}`);
    console.log(`UserOp Hash:   ${result.userOpHash}`);
    console.log(`Batched Calls: ${result.numCalls}`);
    console.log("All calls executed atomically in a single transaction!");
  } else {
    console.log("Exercise incomplete - implement batchUserOperations()");
  }
}

main().catch(console.error);
