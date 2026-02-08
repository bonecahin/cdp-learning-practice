/**
 * Exercise 02: User Operations
 * Module: 05 - Smart Accounts
 *
 * Objective:
 *   Send a user operation through a smart account using ERC-4337.
 *
 * Run:
 *   npx tsx exercises/typescript/05-smart-accounts/ex02-user-operations.ts
 */

import "dotenv/config";

interface Result {
  smartAccount: string;
  userOpHash: string;
  status: string;
}

async function sendUserOperation(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: import { parseEther } from "viem"
  // TODO: const cdp = new CdpClient()
  // TODO: Create owner + smart account
  // TODO: Fund the smart account via faucet
  // TODO: Send a user operation:
  //   const userOp = await cdp.evm.sendUserOperation({
  //     smartAccount,
  //     network: "base-sepolia",
  //     calls: [{
  //       to: "0x0000000000000000000000000000000000000000",
  //       value: parseEther("0"),
  //       data: "0x",
  //     }],
  //   })
  // TODO: Wait for completion:
  //   const receipt = await smartAccount.waitForUserOperation({ userOpHash: userOp.userOpHash })
  // TODO: return { smartAccount: smartAccount.address,
  //                userOpHash: userOp.userOpHash, status: "complete" }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await sendUserOperation();
  if (result) {
    console.log(`Smart Account: ${result.smartAccount}`);
    console.log(`UserOp Hash:   ${result.userOpHash}`);
    console.log(`Status:        ${result.status}`);
  } else {
    console.log("Exercise incomplete - implement sendUserOperation()");
  }
}

main().catch(console.error);
