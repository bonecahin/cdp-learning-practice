/**
 * Exercise 03: Import & Export Accounts
 * Module: 02 - Accounts & Wallets
 *
 * Objective:
 *   Import an existing private key into CDP, then export it to verify roundtrip.
 *
 * Instructions:
 *   1. Create a new account and export its private key
 *   2. Import that key under a different name
 *   3. Verify both accounts have the same address
 *
 * Run:
 *   npx tsx exercises/typescript/02-accounts-and-wallets/ex03-import-account.ts
 */

import "dotenv/config";

interface Result {
  originalAddress: string;
  importedAddress: string;
  keysMatch: boolean;
}

async function roundtripKey(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Create an account with a name:
  //   const original = await cdp.evm.getOrCreateAccount({ name: "original-account" })
  // TODO: Export the private key:
  //   const key = await cdp.evm.exportAccount({ name: "original-account" })
  // TODO: Import the key under a different name:
  //   const imported = await cdp.evm.importAccount({ privateKey: key, name: "imported-copy" })
  // TODO: Compare addresses to verify they match
  // TODO: return { originalAddress: original.address, importedAddress: imported.address,
  //                keysMatch: original.address === imported.address }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await roundtripKey();
  if (result) {
    console.log(`Original:  ${result.originalAddress}`);
    console.log(`Imported:  ${result.importedAddress}`);
    console.log(`Match:     ${result.keysMatch}`);
  } else {
    console.log("Exercise incomplete - implement roundtripKey()");
  }
}

main().catch(console.error);
