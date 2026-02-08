/**
 * Exercise 02: Error Handling
 * Module: 01 - SDK Fundamentals
 *
 * Objective:
 *   Implement proper error handling for CDP API calls.
 *
 * Run:
 *   npx tsx exercises/typescript/01-sdk-fundamentals/ex02-error-handling.ts
 */

import dotenv from "dotenv";
dotenv.config();

interface SafeResult {
  success: boolean;
  address: string | null;
  error: string | null;
}

async function safeCreateAccount(): Promise<SafeResult | null> {
  // TODO: Import CdpClient from "@coinbase/cdp-sdk"
  // TODO: Wrap client creation and account creation in try/catch
  // TODO: On success, return { success: true, address: account.address, error: null }
  // TODO: On error, return { success: false, address: null, error: error.message }
  return null;
}

async function retryWithBackoff<T>(
  fn: () => Promise<T>,
  maxRetries: number = 3
): Promise<T> {
  // TODO: Implement retry logic with exponential backoff
  // TODO: On each retry, wait 2^attempt seconds
  // TODO: If all retries fail, throw the last error
  // Hint: await new Promise(resolve => setTimeout(resolve, 2 ** attempt * 1000))
  throw new Error("Not implemented");
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const result = await safeCreateAccount();
  if (result) {
    if (result.success) {
      console.log(`Account created: ${result.address}`);
    } else {
      console.log(`Error handled gracefully: ${result.error}`);
    }
  } else {
    console.log("Exercise incomplete - implement safeCreateAccount()");
  }
}

main().catch(console.error);
