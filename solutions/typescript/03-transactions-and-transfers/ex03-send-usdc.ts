/**
 * Exercise 03: Send USDC
 * Module: 03 - Transactions & Transfers
 *
 * Objective:
 *   Transfer USDC (ERC-20) tokens between accounts.
 *   USDC uses 6 decimal places, unlike ETH's 18.
 *
 * Run:
 *   npx tsx solutions/typescript/03-transactions-and-transfers/ex03-send-usdc.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";
import { parseUnits } from "viem";

interface Result {
  sender: string;
  receiver: string;
  txHash: string;
  amountUsdc: string;
}

async function sendUsdcTransfer(): Promise<Result | null> {
  const cdp = new CdpClient();
  const sender = await cdp.evm.createAccount();
  const receiver = await cdp.evm.createAccount();

  await cdp.evm.requestFaucet({
    address: sender.address,
    network: "base-sepolia",
    token: "usdc",
  });

  const { transactionHash } = await sender.transfer({
    to: receiver.address,
    amount: parseUnits("0.50", 6),
    token: "usdc",
    network: "base-sepolia",
  });

  return {
    sender: sender.address,
    receiver: receiver.address,
    txHash: transactionHash,
    amountUsdc: "0.50",
  };
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await sendUsdcTransfer();
  if (result) {
    console.log(`Sender:   ${result.sender}`);
    console.log(`Receiver: ${result.receiver}`);
    console.log(`TX Hash:  ${result.txHash}`);
    console.log(`Amount:   ${result.amountUsdc} USDC`);
  } else {
    console.log("Exercise incomplete - implement sendUsdcTransfer()");
  }
}

main().catch(console.error);
