/**
 * Exercise 04: Batch Transfers
 * Module: 03 - Transactions & Transfers
 *
 * Objective:
 *   Send multiple transfers concurrently and track all transaction hashes.
 *
 * Run:
 *   npx tsx solutions/typescript/03-transactions-and-transfers/ex04-batch-transfers.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";
import { parseEther } from "viem";

interface Result {
  sender: string;
  recipients: string[];
  txHashes: string[];
}

async function batchTransfers(recipientCount: number = 3): Promise<Result | null> {
  const cdp = new CdpClient();
  const sender = await cdp.evm.createAccount();

  await cdp.evm.requestFaucet({
    address: sender.address,
    network: "base-sepolia",
    token: "eth",
  });

  const recipientPromises = Array.from({ length: recipientCount }, () =>
    cdp.evm.createAccount()
  );
  const recipients = await Promise.all(recipientPromises);

  const transfers = recipients.map((r) =>
    sender.transfer({
      to: r.address,
      amount: parseEther("0.00001"),
      token: "eth",
      network: "base-sepolia",
    })
  );
  const results = await Promise.all(transfers);
  const txHashes = results.map((r) => r.transactionHash);

  return {
    sender: sender.address,
    recipients: recipients.map((r) => r.address),
    txHashes,
  };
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
