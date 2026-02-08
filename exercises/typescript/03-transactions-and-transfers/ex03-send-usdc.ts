/**
 * Exercise 03: Send USDC
 * Module: 03 - Transactions & Transfers
 *
 * Objective:
 *   Transfer USDC (ERC-20) tokens between accounts.
 *   USDC uses 6 decimal places, unlike ETH's 18.
 *
 * Run:
 *   npx tsx exercises/typescript/03-transactions-and-transfers/ex03-send-usdc.ts
 */

import "dotenv/config";

interface Result {
  sender: string;
  receiver: string;
  txHash: string;
  amountUsdc: string;
}

async function sendUsdcTransfer(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: import { parseUnits } from "viem"
  // TODO: const cdp = new CdpClient()
  // TODO: Create sender and receiver accounts
  // TODO: Fund sender with USDC via faucet:
  //   await cdp.evm.requestFaucet({ address: sender.address, network: "base-sepolia", token: "usdc" })
  // TODO: Transfer USDC:
  //   const { transactionHash } = await sender.transfer({
  //     to: receiver.address,
  //     amount: parseUnits("0.50", 6),  // 0.50 USDC, 6 decimal places
  //     token: "usdc",
  //     network: "base-sepolia",
  //   })
  // TODO: return { sender: sender.address, receiver: receiver.address,
  //                txHash: transactionHash, amountUsdc: "0.50" }
  return null;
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
