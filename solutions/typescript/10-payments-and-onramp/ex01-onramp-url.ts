/**
 * Solution: Onramp URL Generation
 * Module: 10 - Payments & Onramp
 */

import "dotenv/config";
import { CdpClient } from "@coinbase/cdp-sdk";

interface Result {
  destinationAddress: string;
  onrampUrl: string;
}

async function generateOnrampUrl(): Promise<Result | null> {
  try {
    const cdp = new CdpClient();
    const account = await cdp.evm.createAccount();

    const baseUrl = "https://pay.coinbase.com/buy/select-asset";
    const destinationWallets = JSON.stringify([
      { address: account.address, blockchains: ["base"] },
    ]);
    const params = new URLSearchParams({
      destinationWallets,
      defaultAsset: "USDC",
      defaultNetwork: "base",
    });
    const url = `${baseUrl}?${params.toString()}`;

    return {
      destinationAddress: account.address,
      onrampUrl: url,
    };
  } catch (error) {
    console.error("Error:", error);
    return null;
  }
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
