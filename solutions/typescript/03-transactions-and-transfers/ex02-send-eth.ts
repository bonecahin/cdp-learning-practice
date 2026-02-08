/**
 * Exercise 02: Send ETH
 * Module: 03 - Transactions & Transfers
 *
 * Objective:
 *   Transfer ETH between two accounts you control on Base Sepolia.
 *
 * Run:
 *   npx tsx solutions/typescript/03-transactions-and-transfers/ex02-send-eth.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";
import { parseEther } from "viem";

interface Result {
  sender: string;
  receiver: string;
  txHash: string;
  amountWei: string;
}

async function sendEthTransfer(): Promise<Result | null> {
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

  return {
    sender: sender.address,
    receiver: receiver.address,
    txHash: transactionHash,
    amountWei: parseEther("0.0001").toString(),
  };
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await sendEthTransfer();
  if (result) {
    console.log(`Sender:   ${result.sender}`);
    console.log(`Receiver: ${result.receiver}`);
    console.log(`TX Hash:  ${result.txHash}`);
    console.log(`Amount:   ${result.amountWei} wei`);
    console.log(`Explorer: https://sepolia.basescan.org/tx/${result.txHash}`);
  } else {
    console.log("Exercise incomplete - implement sendEthTransfer()");
  }
}

main().catch(console.error);
