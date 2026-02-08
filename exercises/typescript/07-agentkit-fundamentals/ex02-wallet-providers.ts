/**
 * Exercise 02: Wallet Providers
 * Module: 07 - AgentKit Fundamentals
 *
 * Objective:
 *   Explore different wallet providers: CdpWalletProvider and EvmWalletProvider,
 *   and understand when to use each.
 *
 * Run:
 *   npx tsx exercises/typescript/07-agentkit-fundamentals/ex02-wallet-providers.ts
 */

import "dotenv/config";

interface ProviderInfo {
  address: string;
  network: string;
}

interface Result {
  basic: ProviderInfo;
  evm: ProviderInfo;
}

async function compareWalletProviders(): Promise<Result | null> {
  // TODO: Import wallet providers from @coinbase/agentkit:
  //   import { CdpWalletProvider, EvmWalletProvider } from "@coinbase/agentkit";
  // TODO: Create a basic CdpWalletProvider:
  //   const basic = await CdpWalletProvider.configureWithCdp({
  //     networkId: "base-sepolia",
  //   });
  // TODO: Create an EvmWalletProvider (uses a mnemonic phrase for key derivation):
  //   const evm = await EvmWalletProvider.configureWithWallet({
  //     networkId: "base-sepolia",
  //     mnemonicPhrase: process.env.MNEMONIC_PHRASE,
  //   });
  // TODO: Return comparison:
  //   {
  //     basic: { address: basic.getAddress(), network: basic.getNetwork().networkId },
  //     evm: { address: evm.getAddress(), network: evm.getNetwork().networkId },
  //   }
  return null;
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
