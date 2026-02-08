/**
 * Exercise 03: Staking Rewards
 * Module: 06 - Staking
 *
 * Objective:
 *   Query and display staking rewards data.
 *
 * Instructions:
 *   1. Understand the staking rewards data model
 *   2. Build a rewards query request
 *   3. Format and display rewards information
 *
 * Hints:
 *   - Rewards data includes: date, amount, validator, network
 *   - Real rewards queries use the Staking API REST endpoints
 *   - This exercise focuses on data modeling and formatting
 *
 * Docs:
 *   https://docs.cdp.coinbase.com/staking/staking-api/introduction/welcome
 *
 * Run:
 *   npx tsx exercises/typescript/06-staking/ex03-staking-rewards.ts
 */

import "dotenv/config";

interface RewardsQuery {
  stakerAddress: string;
  network: string;
  startDate: string;
  endDate: string;
  fields: string[];
}

interface RewardEntry {
  date: string;
  amount: string;
  validator: string;
  status: string;
}

async function buildRewardsQuery(
  address: string,
  days: number = 30
): Promise<RewardsQuery | null> {
  // TODO: Calculate the date range
  // TODO: Build the query object:
  //   const now = new Date();
  //   const start = new Date(now.getTime() - days * 24 * 60 * 60 * 1000);
  //   return {
  //     stakerAddress: address,
  //     network: "ethereum",
  //     startDate: start.toISOString(),
  //     endDate: now.toISOString(),
  //     fields: ["date", "amount", "validator", "status"],
  //   }
  return null;
}

function formatRewardsReport(rewardsData: RewardEntry[]): string | null {
  // TODO: Format each reward entry into a readable line
  // TODO: Calculate total rewards
  // TODO: Return a multi-line string report
  // Hint:
  //   const lines = rewardsData.map(
  //     (r) => `  ${r.date}  ${r.amount} ETH  ${r.validator}  [${r.status}]`
  //   );
  //   const total = rewardsData.reduce((sum, r) => sum + parseFloat(r.amount), 0);
  //   return [...lines, `  ${"─".repeat(40)}`, `  Total: ${total.toFixed(4)} ETH`].join("\n");
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const { CdpClient } = await import("@coinbase/cdp-sdk");
  const cdp = new CdpClient();
  const account = await cdp.evm.createAccount();
  const query = await buildRewardsQuery(account.address, 30);
  if (query) {
    console.log(`Rewards query for ${query.stakerAddress}:`);
    console.log(`  Period: ${query.startDate.slice(0, 10)} to ${query.endDate.slice(0, 10)}`);

    // Example rewards data for formatting
    const sampleRewards: RewardEntry[] = [
      { date: "2025-01-15", amount: "0.0012", validator: "Coinbase", status: "claimed" },
      { date: "2025-01-16", amount: "0.0013", validator: "Coinbase", status: "claimed" },
    ];
    const report = formatRewardsReport(sampleRewards);
    if (report) {
      console.log(`\nSample Report:\n${report}`);
    }
  } else {
    console.log("Exercise incomplete - implement buildRewardsQuery()");
  }
}

main().catch(console.error);
