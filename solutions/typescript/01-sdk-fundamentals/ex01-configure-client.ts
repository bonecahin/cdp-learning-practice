/**
 * Exercise 01: Configure Client
 * Module: 01 - SDK Fundamentals
 *
 * Objective:
 *   Create a properly configured CDP client, verify connectivity,
 *   and create accounts with and without names.
 *
 * Run:
 *   npx tsx solutions/typescript/01-sdk-fundamentals/ex01-configure-client.ts
 */

import dotenv from "dotenv";
dotenv.config();

import { CdpClient } from "@coinbase/cdp-sdk";

interface Result {
  defaultAccount: string;
  namedAccount: string;
}

async function configureAndVerify(): Promise<Result | null> {
  const cdp = new CdpClient();
  const account1 = await cdp.evm.createAccount();
  const account2 = await cdp.evm.createAccount({ name: "sdk-fundamentals-test" });
  return { defaultAccount: account1.address, namedAccount: account2.address };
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
