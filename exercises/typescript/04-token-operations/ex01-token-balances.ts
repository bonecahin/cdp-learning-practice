/**
 * Exercise 01: Token Balances
 * Module: 04 - Token Operations
 *
 * Objective:
 *   Query token balances for an account on Base Sepolia.
 *   Learn to parse raw amounts into human-readable values.
 *
 * Run:
 *   npx tsx exercises/typescript/04-token-operations/ex01-token-balances.ts
 */

import "dotenv/config";

interface BalanceInfo {
  symbol: string;
  rawAmount: string;
  decimals: number;
  humanAmount: string;
}

function toHumanReadable(rawAmount: string, decimals: number): string {
  // TODO: Convert a raw token amount to human-readable decimal form
  // Hint: const divisor = BigInt(10 ** decimals);
  //       const whole = BigInt(rawAmount) / divisor;
  //       const remainder = BigInt(rawAmount) % divisor;
  //       return `${whole}.${remainder.toString().padStart(decimals, "0")}`;
  return "";
}

async function checkBalances(): Promise<BalanceInfo[] | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: Create an EVM account
  // TODO: Request faucet funds (ETH and USDC):
  //   await cdp.evm.requestFaucet({ address: account.address, network: "base-sepolia", token: "eth" })
  //   await cdp.evm.requestFaucet({ address: account.address, network: "base-sepolia", token: "usdc" })
  // TODO: Query balances:
  //   const balances = await account.listTokenBalances({ network: "base-sepolia" })
  // TODO: Return list of parsed balance objects
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const results = await checkBalances();
  if (results) {
    console.log("Token Balances:");
    console.log("-".repeat(50));
    for (const b of results) {
      console.log(`  ${b.symbol.padStart(6)}: ${b.humanAmount} (raw: ${b.rawAmount})`);
    }
  } else {
    console.log("Exercise incomplete - implement checkBalances()");
  }
}

main().catch(console.error);
