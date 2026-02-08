/**
 * Exercise 01: Token Balances
 * Module: 04 - Token Operations
 *
 * Objective:
 *   Query token balances for an account on Base Sepolia.
 *   Learn to parse raw amounts into human-readable values.
 *
 * Run:
 *   npx tsx solutions/typescript/04-token-operations/ex01-token-balances.ts
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";

interface BalanceInfo {
  symbol: string;
  rawAmount: string;
  decimals: number;
  humanAmount: string;
}

function toHumanReadable(rawAmount: string, decimals: number): string {
  const divisor = BigInt(10) ** BigInt(decimals);
  const whole = BigInt(rawAmount) / divisor;
  const remainder = BigInt(rawAmount) % divisor;
  return `${whole}.${remainder.toString().padStart(decimals, "0")}`;
}

async function checkBalances(): Promise<BalanceInfo[] | null> {
  const cdp = new CdpClient();
  const account = await cdp.evm.createAccount();

  await cdp.evm.requestFaucet({ address: account.address, network: "base-sepolia", token: "eth" });
  await cdp.evm.requestFaucet({ address: account.address, network: "base-sepolia", token: "usdc" });

  const balances = await account.listTokenBalances({ network: "base-sepolia" });

  return balances.balances.map((b: any) => ({
    symbol: b.token.symbol,
    rawAmount: String(b.amount),
    decimals: b.token.decimals,
    humanAmount: toHumanReadable(String(b.amount), b.token.decimals),
  }));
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
