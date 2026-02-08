/**
 * Exercise 02: Stake ETH
 * Module: 06 - Staking
 *
 * Objective:
 *   Build and understand an ETH staking operation.
 *
 * Instructions:
 *   1. Create an account that would be used for staking
 *   2. Understand the staking operation flow (context -> build -> sign -> broadcast)
 *   3. Build a mock staking request to understand the data model
 *
 * Hints:
 *   - Staking operations follow: get context -> build operation -> sign -> broadcast
 *   - Real staking requires mainnet ETH
 *   - This exercise focuses on understanding the workflow
 *
 * Docs:
 *   https://docs.cdp.coinbase.com/staking/staking-api/introduction/welcome
 *
 * Run:
 *   npx tsx exercises/typescript/06-staking/ex02-stake-eth.ts
 */

import "dotenv/config";

interface StakingRequest {
  action: string;
  network: string;
  stakerAddress: string;
  amount: string;
  stakingType: string;
  workflowSteps: string[];
  status: string;
}

async function buildStakingRequest(
  address: string,
  amountEth: string = "0.1"
): Promise<StakingRequest | null> {
  // TODO: Build a staking request object that represents what would be sent:
  // TODO: return {
  //   action: "stake",
  //   network: "ethereum",
  //   stakerAddress: address,
  //   amount: amountEth,
  //   stakingType: "shared",
  //   workflowSteps: ["get_context", "build_operation", "sign", "broadcast"],
  //   status: "built",
  // }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const { CdpClient } = await import("@coinbase/cdp-sdk");
  const cdp = new CdpClient();
  const account = await cdp.evm.createAccount();
  const request = await buildStakingRequest(account.address);
  if (request) {
    console.log(`Staking request for ${request.stakerAddress}:`);
    console.log(`  Action: ${request.action}`);
    console.log(`  Amount: ${request.amount} ETH`);
    console.log(`  Steps: ${request.workflowSteps.join(" -> ")}`);
  } else {
    console.log("Exercise incomplete - implement buildStakingRequest()");
  }
}

main().catch(console.error);
