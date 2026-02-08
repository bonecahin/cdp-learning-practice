/**
 * Exercise 02: User Operations
 * Module: 05 - Smart Accounts
 *
 * Objective:
 *   Send a user operation through a smart account using ERC-4337.
 *
 * Run:
 *   npx tsx solutions/typescript/05-smart-accounts/ex02-user-operations.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";
import { parseEther } from "viem";

interface Result {
  smartAccount: string;
  userOpHash: string;
  status: string;
}

async function sendUserOperation(): Promise<Result | null> {
  const cdp = new CdpClient();
  const owner = await cdp.evm.createAccount();
  const smartAccount = await cdp.evm.createSmartAccount({ owner });

  await cdp.evm.requestFaucet({
    address: smartAccount.address,
    network: "base-sepolia",
    token: "eth",
  });

  const userOp = await cdp.evm.sendUserOperation({
    smartAccount,
    network: "base-sepolia",
    calls: [{
      to: "0x0000000000000000000000000000000000000000",
      value: parseEther("0"),
      data: "0x",
    }],
  });

  const receipt = await smartAccount.waitForUserOperation({ userOpHash: userOp.userOpHash });

  return {
    smartAccount: smartAccount.address,
    userOpHash: userOp.userOpHash,
    status: "complete",
  };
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
