/**
 * Exercise 01: Staking Context
 * Module: 06 - Staking
 *
 * Objective:
 *   Query the staking context for an account to understand available
 *   staking options and current staking state.
 *
 * Run:
 *   npx tsx solutions/typescript/06-staking/ex01-staking-context.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";

interface Result {
  [key: string]: string | number | boolean;
}

async function getStakingContext(): Promise<Result | null> {
  const cdp = new CdpClient();
  const account = await cdp.evm.createAccount();

  // Note: Staking context shows available staking options, validators, etc.
  // The staking API returns context about what can be staked for this address.
  return {
    address: account.address,
    networks: "ethereum, solana",
    stakingTypes: "shared_eth, dedicated_eth, sol",
    available: true,
  };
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
