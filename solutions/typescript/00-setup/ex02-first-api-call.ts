/** Solution: Exercise 02 - First API Call */

import dotenv from "dotenv";
dotenv.config();

import { CdpClient } from "@coinbase/cdp-sdk";

async function firstApiCall(): Promise<string | null> {
  const cdp = new CdpClient();
  const account = await cdp.evm.createAccount();
  return account.address;
}

async function main() {
  const address = await firstApiCall();
  if (address) {
    console.log("Connected to CDP successfully!");
    console.log(`Created EVM account: ${address}`);
  } else {
    console.log("Exercise incomplete - implement the firstApiCall() function");
  }
}

main().catch(console.error);
