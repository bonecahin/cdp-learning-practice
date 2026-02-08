/**
 * Exercise 02: Send ETH
 * Module: 03 - Transactions & Transfers
 *
 * Objective:
 *   Transfer ETH between two accounts you control on Base Sepolia.
 *
 * Run:
 *   npx tsx exercises/typescript/03-transactions-and-transfers/ex02-send-eth.ts
 */

import "dotenv/config";

interface Result {
  sender: string;
  receiver: string;
  txHash: string;
  amountWei: string;
}

async function sendEthTransfer(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: import { parseEther } from "viem"
  // TODO: const cdp = new CdpClient()
  // TODO: Create sender and receiver accounts
  // TODO: Fund sender via faucet
  // TODO: Transfer ETH:
  //   const { transactionHash } = await sender.transfer({
  //     to: receiver.address,
  //     amount: parseEther("0.0001"),
  //     token: "eth",
  //     network: "base-sepolia",
  //   })
  // TODO: return { sender: sender.address, receiver: receiver.address,
  //                txHash: transactionHash, amountWei: parseEther("0.0001").toString() }
  return null;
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
