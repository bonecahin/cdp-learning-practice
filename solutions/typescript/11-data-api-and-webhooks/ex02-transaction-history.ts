/**
 * Solution: Transaction History
 * Module: 11 - Data API & Webhooks
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";
import { parseEther } from "viem";

interface TransactionRecord {
  hash: string;
  from: string;
  to: string;
  value: string;
  status: string;
}

async function createTransactionHistory(): Promise<TransactionRecord[] | null> {
  try {
    const cdp = new CdpClient();
    const sender = await cdp.evm.createAccount();
    const receiver = await cdp.evm.createAccount();

    await cdp.evm.requestFaucet({
      address: sender.address,
      network: "base-sepolia",
      token: "eth",
    });

    const { transactionHash } = await sender.transfer({
      to: receiver.address,
      amount: parseEther("0.0001"),
      token: "eth",
      network: "base-sepolia",
    });

    return [
      {
        hash: transactionHash,
        from: sender.address,
        to: receiver.address,
        value: "0.0001 ETH",
        status: "sent",
      },
    ];
  } catch (error) {
    console.error("Error:", error);
    return null;
  }
}

function formatTransactionReport(transactions: TransactionRecord[]): string | null {
  if (!transactions.length) return "No transactions found.";

  const lines = ["Transaction History", "=".repeat(60)];
  transactions.forEach((tx, i) => {
    lines.push(`  #${i + 1}`);
    lines.push(`    Hash:   ${tx.hash}`);
    lines.push(`    From:   ${tx.from}`);
    lines.push(`    To:     ${tx.to}`);
    lines.push(`    Value:  ${tx.value}`);
    lines.push(`    Status: ${tx.status}`);
  });
  lines.push("=".repeat(60));
  lines.push(`Total transactions: ${transactions.length}`);
  return lines.join("\n");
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
