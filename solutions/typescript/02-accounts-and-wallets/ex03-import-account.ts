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
 *   npx tsx solutions/typescript/02-accounts-and-wallets/ex03-import-account.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";

interface Result {
  originalAddress: string;
  importedAddress: string;
  keysMatch: boolean;
}

async function roundtripKey(): Promise<Result | null> {
  const cdp = new CdpClient();
  const original = await cdp.evm.getOrCreateAccount({ name: "original-account" });
  const key = await cdp.evm.exportAccount({ name: "original-account" });
  const imported = await cdp.evm.importAccount({ privateKey: `0x${key}`, name: "imported-copy" });
  return {
    originalAddress: original.address,
    importedAddress: imported.address,
    keysMatch: original.address === imported.address,
  };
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
