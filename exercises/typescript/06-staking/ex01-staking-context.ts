/**
 * Exercise 01: Staking Context
 * Module: 06 - Staking
 *
 * Objective:
 *   Query the staking context for an account to understand available
 *   staking options and current staking state.
 *
 * Run:
 *   npx tsx exercises/typescript/06-staking/ex01-staking-context.ts
 */

import "dotenv/config";

interface Result {
  [key: string]: string | number | boolean;
}

async function getStakingContext(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Create an account
  // TODO: Get staking context (this is a read-only operation):
  //   const context = await cdp.evm.getStakingContext({
  //     address: account.address,
  //     network: "ethereum-mainnet",
  //     assetId: "eth",
  //   })
  // TODO: Return context information
  // Note: Staking context shows available staking options, validators, etc.
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await getStakingContext();
  if (result) {
    console.log("Staking Context:");
    for (const [key, value] of Object.entries(result)) {
      console.log(`  ${key}: ${value}`);
    }
  } else {
    console.log("Exercise incomplete - implement getStakingContext()");
  }
}

main().catch(console.error);
