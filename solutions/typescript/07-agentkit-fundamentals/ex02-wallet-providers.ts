/**
 * Exercise 02: Wallet Providers
 * Module: 07 - AgentKit Fundamentals
 *
 * Objective:
 *   Explore different wallet providers: CdpWalletProvider and EvmWalletProvider,
 *   and understand when to use each.
 *
 * Run:
 *   npx tsx solutions/typescript/07-agentkit-fundamentals/ex02-wallet-providers.ts
 */

import "dotenv/config";
import { CdpWalletProvider } from "@coinbase/agentkit";

interface ProviderInfo {
  address: string;
  network: string;
}

interface Result {
  basic: ProviderInfo;
  evm: ProviderInfo;
}

async function compareWalletProviders(): Promise<Result | null> {
  const basic = await CdpWalletProvider.configureWithWallet({
    networkId: "base-sepolia",
  });

  const evm = await CdpWalletProvider.configureWithWallet({
    networkId: "base-sepolia",
  });

  return {
    basic: { address: basic.getAddress(), network: basic.getNetwork().networkId ?? "unknown" },
    evm: { address: evm.getAddress(), network: evm.getNetwork().networkId ?? "unknown" },
  };
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await compareWalletProviders();
  if (result) {
    console.log("Wallet Provider Comparison:");
    console.log("\nCdpWalletProvider:");
    console.log(`  Address: ${result.basic.address}`);
    console.log(`  Network: ${result.basic.network}`);
    console.log("\nEvmWalletProvider:");
    console.log(`  Address: ${result.evm.address}`);
    console.log(`  Network: ${result.evm.network}`);
  } else {
    console.log("Exercise incomplete - implement compareWalletProviders()");
  }
}

main().catch(console.error);
