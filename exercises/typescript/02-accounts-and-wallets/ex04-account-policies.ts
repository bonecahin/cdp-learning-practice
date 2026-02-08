/**
 * Exercise 04: Account Policies
 * Module: 02 - Accounts & Wallets
 *
 * Objective:
 *   Create and manage transaction policies for CDP accounts.
 *   Policies restrict what transactions an account can sign.
 *
 * Instructions:
 *   1. Create a project-level policy with value limits
 *   2. Create an account (project-scoped policies apply to all accounts)
 *   3. List existing policies to verify creation
 *
 * Run:
 *   npx tsx exercises/typescript/02-accounts-and-wallets/ex04-account-policies.ts
 */

import "dotenv/config";

interface Result {
  policyId: string;
  accountAddress: string;
  policyDescription: string;
  totalPolicies: number;
}

async function createPolicyAndAccount(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Create a policy limiting ETH value to <= 0.01 ETH:
  //   const policy = await cdp.policies.createPolicy({
  //     policy: {
  //       scope: "project",
  //       description: "Learning exercise - limit to 0.01 ETH",
  //       rules: [{
  //         action: "accept",
  //         operation: "signEvmTransaction",
  //         criteria: [{
  //           type: "ethValue",
  //           ethValue: "10000000000000000",
  //           operator: "<=",
  //         }],
  //       }],
  //     },
  //   })
  // TODO: Create an account (project-scoped policies apply to all accounts):
  //   const account = await cdp.evm.createAccount()
  // TODO: List policies to verify creation:
  //   const policies = await cdp.policies.listPolicies({ scope: "project" })
  // TODO: return { policyId: policy.id, accountAddress: account.address,
  //                policyDescription: policy.description, totalPolicies: policies.length }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await createPolicyAndAccount();
  if (result) {
    console.log(`Policy created:  ${result.policyId}`);
    console.log(`Description:     ${result.policyDescription}`);
    console.log(`Bound account:   ${result.accountAddress}`);
  } else {
    console.log("Exercise incomplete - implement createPolicyAndAccount()");
  }
}

main().catch(console.error);
