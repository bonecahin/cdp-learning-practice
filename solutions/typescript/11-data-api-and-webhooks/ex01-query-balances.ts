/**
 * Solution: Query Balances via Data API
 * Module: 11 - Data API & Webhooks
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";

interface TokenBalance {
  symbol: string;
  amount: string;
  decimals: number;
}

interface Result {
  address: string;
  network: string;
  balances: TokenBalance[];
}

async function queryBalancesDataApi(): Promise<Result | null> {
  try {
    const cdp = new CdpClient();
    const account = await cdp.evm.createAccount();

    await cdp.evm.requestFaucet({
      address: account.address,
      network: "base-sepolia",
      token: "eth",
    });
    await cdp.evm.requestFaucet({
      address: account.address,
      network: "base-sepolia",
      token: "usdc",
    });

    const balances = await account.listTokenBalances({
      network: "base-sepolia",
    });

    const parsed: TokenBalance[] = balances.balances.map((b: any) => ({
      symbol: b.token.symbol,
      amount: String(b.amount),
      decimals: b.token.decimals,
    }));

    return {
      address: account.address,
      network: "base-sepolia",
      balances: parsed,
    };
  } catch (error) {
    console.error("Error:", error);
    return null;
  }
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await queryBalancesDataApi();
  if (result) {
    console.log(`Address: ${result.address}`);
    console.log(`Network: ${result.network}`);
    console.log("\nBalances:");
    for (const b of result.balances) {
      console.log(`  ${b.symbol}: ${b.amount} (${b.decimals} decimals)`);
    }
  } else {
    console.log("Exercise incomplete - implement queryBalancesDataApi()");
  }
}

main().catch(console.error);
