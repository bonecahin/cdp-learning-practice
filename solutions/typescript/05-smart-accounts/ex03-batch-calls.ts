/**
 * Exercise 03: Batch Calls
 * Module: 05 - Smart Accounts
 *
 * Objective:
 *   Batch multiple calls into a single user operation.
 *   This is a key advantage of smart accounts over EOAs.
 *
 * Run:
 *   npx tsx solutions/typescript/05-smart-accounts/ex03-batch-calls.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";
import { parseEther } from "viem";

interface Result {
  smartAccount: string;
  userOpHash: string;
  numCalls: number;
}

async function batchUserOperations(): Promise<Result | null> {
  const cdp = new CdpClient();
  const owner = await cdp.evm.createAccount();
  const smartAccount = await cdp.evm.createSmartAccount({ owner });

  await cdp.evm.requestFaucet({
    address: smartAccount.address,
    network: "base-sepolia",
    token: "eth",
  });

  const calls = [
    { to: "0x0000000000000000000000000000000000000001" as const, value: parseEther("0"), data: "0x" as const },
    { to: "0x0000000000000000000000000000000000000002" as const, value: parseEther("0"), data: "0x" as const },
  ];

  const userOp = await cdp.evm.sendUserOperation({
    smartAccount,
    network: "base-sepolia",
    calls,
  });

  return {
    smartAccount: smartAccount.address,
    userOpHash: userOp.userOpHash,
    numCalls: calls.length,
  };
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
