/**
 * Exercise 02: Create Solana Account
 * Module: 02 - Accounts & Wallets
 *
 * Objective:
 *   Create a Solana account and compare the address format with EVM accounts.
 *
 * Instructions:
 *   1. Create both an EVM and Solana account
 *   2. Compare the address formats
 *   3. Note: Solana addresses are base58-encoded, 32-44 characters
 *
 * Run:
 *   npx tsx exercises/typescript/02-accounts-and-wallets/ex02-create-solana-account.ts
 */

import "dotenv/config";

interface Result {
  evmAddress: string;
  solanaAddress: string;
}

async function createBothAccounts(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Create an EVM account: const evm = await cdp.evm.createAccount()
  // TODO: Create a Solana account: const sol = await cdp.solana.createAccount()
  // TODO: return { evmAddress: evm.address, solanaAddress: sol.address }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await createBothAccounts();
  if (result) {
    console.log("Account Comparison:");
    console.log(`  EVM address:    ${result.evmAddress}`);
    console.log(`  EVM format:     0x-prefixed, 42 chars, hex`);
    console.log(`  Solana address: ${result.solanaAddress}`);
    console.log(`  Solana format:  base58, 32-44 chars`);
  } else {
    console.log("Exercise incomplete - implement createBothAccounts()");
  }
}

main().catch(console.error);
