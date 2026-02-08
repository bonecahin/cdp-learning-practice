/**
 * Exercise 01: Request Faucet Funds
 * Module: 03 - Transactions & Transfers
 *
 * Objective:
 *   Create an account, request testnet ETH from the faucet, and verify the balance.
 *
 * Run:
 *   npx tsx solutions/typescript/03-transactions-and-transfers/ex01-faucet-funds.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";

interface Result {
  address: string;
  faucetTxHash: string;
  balances: string[];
}

async function fundAccount(): Promise<Result | null> {
  const cdp = new CdpClient();
  const account = await cdp.evm.createAccount();
  const faucet = await cdp.evm.requestFaucet({
    address: account.address,
    network: "base-sepolia",
    token: "eth",
  });
  const balances = await account.listTokenBalances({ network: "base-sepolia" });
  return {
    address: account.address,
    faucetTxHash: faucet.transactionHash,
    balances: balances.balances.map((b: any) => String(b)),
  };
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await fundAccount();
  if (result) {
    console.log(`Account:    ${result.address}`);
    console.log(`Faucet TX:  ${result.faucetTxHash}`);
    console.log(`Balances:   ${JSON.stringify(result.balances)}`);
  } else {
    console.log("Exercise incomplete - implement fundAccount()");
  }
}

main().catch(console.error);
