/**
 * Exercise 01: Query Balances via Data API
 * Module: 11 - Data API & Webhooks
 *
 * Objective:
 *   Use the CDP Data API to query wallet balances and token information.
 *
 * Run:
 *   npx tsx exercises/typescript/11-data-api-and-webhooks/ex01-query-balances.ts
 *
 * Docs:
 *   https://docs.cdp.coinbase.com/data/get-started/overview
 */

import "dotenv/config";

interface TokenBalance {
  symbol: string;
  amount: string;
  decimals: number;
}

interface Result {
  address: string;
  network: string;
  balances: TokenBalance[];
}

async function queryBalancesDataApi(): Promise<Result | null> {
  // TODO: Import CdpClient from @coinbase/cdp-sdk:
  //   import { CdpClient } from "@coinbase/cdp-sdk";
  // TODO: Create a CDP client:
  //   const cdp = new CdpClient();
  // TODO: Create an account and fund it:
  //   const account = await cdp.evm.createAccount();
  //   await cdp.evm.requestFaucet({ address: account.address, network: "base-sepolia", token: "eth" });
  // TODO: Query balances using the account method:
  //   const balances = await account.listTokenBalances({ network: "base-sepolia" });
  // TODO: Parse each balance into a readable format:
  //   const parsed: TokenBalance[] = balances.map((b) => ({
  //     symbol: b.token.symbol,
  //     amount: b.amount,
  //     decimals: b.token.decimals,
  //   }));
  // TODO: Return { address: account.address, network: "base-sepolia", balances: parsed }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await queryBalancesDataApi();
  if (result) {
    console.log(`Address: ${result.address}`);
    console.log(`Network: ${result.network}`);
    console.log("\nBalances:");
    for (const b of result.balances) {
      console.log(`  ${b.symbol}: ${b.amount} (${b.decimals} decimals)`);
    }
  } else {
    console.log("Exercise incomplete - implement queryBalancesDataApi()");
  }
}

main().catch(console.error);
