/**
 * Exercise 02: Error Handling
 * Module: 01 - SDK Fundamentals
 *
 * Objective:
 *   Implement proper error handling for CDP API calls.
 *
 * Run:
 *   npx tsx solutions/typescript/01-sdk-fundamentals/ex02-error-handling.ts
 */

import dotenv from "dotenv";
dotenv.config();

import { CdpClient } from "@coinbase/cdp-sdk";

interface SafeResult {
  success: boolean;
  address: string | null;
  error: string | null;
}

async function safeCreateAccount(): Promise<SafeResult | null> {
  try {
    const cdp = new CdpClient();
    const account = await cdp.evm.createAccount();
    return { success: true, address: account.address, error: null };
  } catch (error: any) {
    return { success: false, address: null, error: error.message };
  }
}

async function retryWithBackoff<T>(
  fn: () => Promise<T>,
  maxRetries: number = 3
): Promise<T> {
  let lastError: Error | undefined;
  for (let attempt = 0; attempt < maxRetries; attempt++) {
    try {
      return await fn();
    } catch (error: any) {
      lastError = error;
      await new Promise((resolve) => setTimeout(resolve, 2 ** attempt * 1000));
    }
  }
  throw lastError;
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
