/**
 * Exercise 04: Batch Transfers
 * Module: 03 - Transactions & Transfers
 *
 * Objective:
 *   Send multiple transfers concurrently and track all transaction hashes.
 *
 * Run:
 *   npx tsx exercises/typescript/03-transactions-and-transfers/ex04-batch-transfers.ts
 */

import "dotenv/config";

interface Result {
  sender: string;
  recipients: string[];
  txHashes: string[];
}

async function batchTransfers(recipientCount: number = 3): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: import { parseEther } from "viem"
  // TODO: const cdp = new CdpClient()
  // TODO: Create a sender account and fund it via faucet
  // TODO: Create multiple recipient accounts
  // TODO: Use Promise.all to send transfers concurrently:
  //   const transfers = recipients.map((r) =>
  //     sender.transfer({
  //       to: r.address,
  //       amount: parseEther("0.00001"),
  //       token: "eth",
  //       network: "base-sepolia",
  //     })
  //   );
  //   const results = await Promise.all(transfers);
  //   const txHashes = results.map((r) => r.transactionHash);
  // TODO: return { sender: sender.address,
  //                recipients: recipients.map((r) => r.address),
  //                txHashes }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await batchTransfers();
  if (result) {
    console.log(`Sender: ${result.sender}`);
    console.log(`Recipients (${result.recipients.length}):`);
    result.recipients.forEach((addr, i) => {
      console.log(`  ${i + 1}. ${addr} -> TX: ${result.txHashes[i]}`);
    });
  } else {
    console.log("Exercise incomplete - implement batchTransfers()");
  }
}

main().catch(console.error);
