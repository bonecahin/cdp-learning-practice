/**
 * Exercise 01: Configure Client
 * Module: 01 - SDK Fundamentals
 *
 * Objective:
 *   Create a properly configured CDP client, verify connectivity,
 *   and create accounts with and without names.
 *
 * Run:
 *   npx tsx exercises/typescript/01-sdk-fundamentals/ex01-configure-client.ts
 */

import dotenv from "dotenv";
dotenv.config();

interface Result {
  defaultAccount: string;
  namedAccount: string;
}

async function configureAndVerify(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Create a default account: const account1 = await cdp.evm.createAccount()
  // TODO: Create a named account: const account2 = await cdp.evm.createAccount({ name: "sdk-fundamentals-test" })
  // TODO: return { defaultAccount: account1.address, namedAccount: account2.address }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await configureAndVerify();
  if (result) {
    console.log("Client configured successfully!");
    console.log(`  Default account: ${result.defaultAccount}`);
    console.log(`  Named account:   ${result.namedAccount}`);
  } else {
    console.log("Exercise incomplete - implement configureAndVerify()");
  }
}

main().catch(console.error);
