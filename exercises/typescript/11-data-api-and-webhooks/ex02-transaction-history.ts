/**
 * Exercise 02: Transaction History
 * Module: 11 - Data API & Webhooks
 *
 * Objective:
 *   Query and display transaction history for an account.
 *
 * Instructions:
 *   1. Create accounts and perform some transactions
 *   2. Query the transaction history
 *   3. Format the results
 *
 * Hints:
 *   - After transfers, query account activities
 *   - Transaction data includes hash, from, to, value, status
 *
 * Run:
 *   npx tsx exercises/typescript/11-data-api-and-webhooks/ex02-transaction-history.ts
 *
 * Docs:
 *   https://docs.cdp.coinbase.com/data/get-started/overview
 */

import "dotenv/config";

interface TransactionRecord {
  hash: string;
  from: string;
  to: string;
  value: string;
  status: string;
}

async function createTransactionHistory(): Promise<TransactionRecord[] | null> {
  // TODO: Import CdpClient from @coinbase/cdp-sdk:
  //   import { CdpClient } from "@coinbase/cdp-sdk";
  //   import { parseEther } from "viem";
  // TODO: Create a CDP client:
  //   const cdp = new CdpClient();
  // TODO: Create sender and receiver accounts:
  //   const sender = await cdp.evm.createAccount();
  //   const receiver = await cdp.evm.createAccount();
  // TODO: Fund sender from faucet:
  //   await cdp.evm.requestFaucet({ address: sender.address, network: "base-sepolia", token: "eth" });
  // TODO: Perform a transfer:
  //   const { transactionHash } = await sender.transfer({
  //     to: receiver.address, amount: parseEther("0.0001"), token: "eth", network: "base-sepolia",
  //   });
  // TODO: Record the transaction:
  //   return [{
  //     hash: transactionHash,
  //     from: sender.address,
  //     to: receiver.address,
  //     value: "0.0001 ETH",
  //     status: "sent",
  //   }];
  return null;
}

function formatTransactionReport(transactions: TransactionRecord[]): string | null {
  // TODO: Format each transaction into a readable line:
  //   const lines = transactions.map((tx, i) =>
  //     `${i + 1}. ${tx.hash}\n   From: ${tx.from}\n   To:   ${tx.to}\n   Value: ${tx.value}\n   Status: ${tx.status}`
  //   );
  // TODO: Include total transaction count:
  //   return `Transaction Report (${transactions.length} transactions)\n${"=".repeat(50)}\n${lines.join("\n\n")}`;
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const txs = await createTransactionHistory();
  if (txs) {
    const report = formatTransactionReport(txs);
    if (report) {
      console.log(report);
    }
  } else {
    console.log("Exercise incomplete");
  }
}

main().catch(console.error);
