/**
 * Exercise 01: Request Faucet Funds
 * Module: 03 - Transactions & Transfers
 *
 * Objective:
 *   Create an account, request testnet ETH from the faucet, and verify the balance.
 *
 * Run:
 *   npx tsx exercises/typescript/03-transactions-and-transfers/ex01-faucet-funds.ts
 */

import "dotenv/config";

interface Result {
  address: string;
  faucetTxHash: string;
  balances: string[];
}

async function fundAccount(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Create an EVM account
  // TODO: Request faucet funds:
  //   const faucet = await cdp.evm.requestFaucet({
  //     address: account.address, network: "base-sepolia", token: "eth",
  //   })
  // TODO: Check balances:
  //   const balances = await account.listTokenBalances({ network: "base-sepolia" })
  // TODO: return { address: account.address, faucetTxHash: faucet.transactionHash,
  //                balances: balances.map((b: any) => String(b)) }
  return null;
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
