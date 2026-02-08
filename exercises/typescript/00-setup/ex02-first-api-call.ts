/**
 * Exercise 02: First API Call
 * Module: 00 - Setup
 *
 * Objective:
 *   Create a CDP client, connect to the API, and create your first EVM account.
 *
 * Run:
 *   npx tsx exercises/typescript/00-setup/ex02-first-api-call.ts
 *
 * Expected Output:
 *   Connected to CDP successfully!
 *   Created EVM account: 0x... (42-character hex address)
 */

import dotenv from "dotenv";
dotenv.config();

async function firstApiCall(): Promise<string | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: Create a new CdpClient instance: const cdp = new CdpClient()
  // TODO: Create an EVM account: const account = await cdp.evm.createAccount()
  // TODO: Return account.address
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const address = await firstApiCall();
  if (address) {
    console.log("Connected to CDP successfully!");
    console.log(`Created EVM account: ${address}`);
  } else {
    console.log("Exercise incomplete - implement the firstApiCall() function");
  }
}

main().catch(console.error);
