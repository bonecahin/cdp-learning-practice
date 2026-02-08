/**
 * Exercise 01: Create Smart Account
 * Module: 05 - Smart Accounts
 *
 * Objective:
 *   Create an ERC-4337 smart account (account abstraction) owned by an EOA.
 *
 * Run:
 *   npx tsx solutions/typescript/05-smart-accounts/ex01-create-smart-account.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";

interface Result {
  ownerAddress: string;
  smartAccountAddress: string;
}

async function createSmartAccount(): Promise<Result | null> {
  const cdp = new CdpClient();
  const owner = await cdp.evm.createAccount();
  const smart = await cdp.evm.createSmartAccount({ owner });
  return { ownerAddress: owner.address, smartAccountAddress: smart.address };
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
