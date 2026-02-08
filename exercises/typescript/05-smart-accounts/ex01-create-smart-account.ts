/**
 * Exercise 01: Create Smart Account
 * Module: 05 - Smart Accounts
 *
 * Objective:
 *   Create an ERC-4337 smart account (account abstraction) owned by an EOA.
 *
 * Run:
 *   npx tsx exercises/typescript/05-smart-accounts/ex01-create-smart-account.ts
 */

import "dotenv/config";

interface Result {
  ownerAddress: string;
  smartAccountAddress: string;
}

async function createSmartAccount(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Create an owner account: const owner = await cdp.evm.createAccount()
  // TODO: Create a smart account: const smart = await cdp.evm.createSmartAccount({ owner })
  // TODO: return { ownerAddress: owner.address, smartAccountAddress: smart.address }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await createSmartAccount();
  if (result) {
    console.log(`Owner (EOA):     ${result.ownerAddress}`);
    console.log(`Smart Account:   ${result.smartAccountAddress}`);
    console.log("Note: Smart accounts are contract addresses, different from the owner EOA");
  } else {
    console.log("Exercise incomplete - implement createSmartAccount()");
  }
}

main().catch(console.error);
