/**
 * Exercise 01: Create EVM Account
 * Module: 02 - Accounts & Wallets
 *
 * Objective:
 *   Create a new EVM account using the CDP SDK, verify it has a valid address,
 *   and request testnet funds from the faucet.
 *
 * Instructions:
 *   1. Create a CdpClient
 *   2. Create a new EVM account on Base Sepolia
 *   3. Verify the address starts with 0x and is 42 characters
 *   4. Request faucet funds for the account
 *
 * Run:
 *   npx tsx exercises/typescript/02-accounts-and-wallets/ex01-create-evm-account.ts
 */

import "dotenv/config";

interface Result {
  address: string;
  faucetRequested: boolean;
}

async function createEvmAccount(): Promise<Result | null> {
  // TODO: import { CdpClient } from "@coinbase/cdp-sdk"
  // TODO: const cdp = new CdpClient()
  // TODO: const account = await cdp.evm.createAccount()
  // TODO: await cdp.evm.requestFaucet({ address: account.address, network: "base-sepolia", token: "eth" })
  // TODO: return { address: account.address, faucetRequested: true }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await createEvmAccount();
  if (result) {
    console.log(`Account created: ${result.address}`);
    console.log(`Valid EVM address: ${result.address.startsWith("0x") && result.address.length === 42}`);
    console.log(`Faucet requested: ${result.faucetRequested}`);
  } else {
    console.log("Exercise incomplete - implement createEvmAccount()");
  }
}

main().catch(console.error);
