/**
 * Exercise 01: Onramp URL Generation
 * Module: 10 - Payments & Onramp
 *
 * Objective:
 *   Generate a Coinbase Onramp URL that lets users buy crypto with fiat.
 *
 * Run:
 *   npx tsx exercises/typescript/10-payments-and-onramp/ex01-onramp-url.ts
 *
 * Docs:
 *   https://docs.cdp.coinbase.com/onramp-&-offramp/introduction/welcome
 */

import "dotenv/config";

interface Result {
  destinationAddress: string;
  onrampUrl: string;
}

async function generateOnrampUrl(): Promise<Result | null> {
  // TODO: Import CdpClient from @coinbase/cdp-sdk:
  //   import { CdpClient } from "@coinbase/cdp-sdk";
  // TODO: Create a CDP client and an EVM account:
  //   const cdp = new CdpClient();
  //   const account = await cdp.evm.createAccount();
  // TODO: Construct the Coinbase Onramp URL:
  //   const baseUrl = "https://pay.coinbase.com/buy/select-asset";
  //   const destinationWallets = JSON.stringify([
  //     { address: account.address, blockchains: ["base"] },
  //   ]);
  //   const params = new URLSearchParams({
  //     destinationWallets, defaultAsset: "USDC", defaultNetwork: "base",
  //   });
  //   const url = `${baseUrl}?${params.toString()}`;
  // TODO: Return { destinationAddress: account.address, onrampUrl: url }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await generateOnrampUrl();
  if (result) {
    console.log(`Destination: ${result.destinationAddress}`);
    console.log(`Onramp URL:  ${result.onrampUrl}`);
  } else {
    console.log("Exercise incomplete - implement generateOnrampUrl()");
  }
}

main().catch(console.error);
