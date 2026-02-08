/**
 * Exercise 03: Async Patterns
 * Module: 01 - SDK Fundamentals
 *
 * Objective:
 *   Work with concurrent operations using Promise.all,
 *   compare sequential vs parallel performance.
 *
 * Run:
 *   npx tsx exercises/typescript/01-sdk-fundamentals/ex03-async-patterns.ts
 */

import dotenv from "dotenv";
dotenv.config();

async function createAccountsSequential(count: number): Promise<string[]> {
  // TODO: Import CdpClient and create instance
  // TODO: Create 'count' accounts one after another in a for loop
  // TODO: Return array of addresses
  return [];
}

async function createAccountsConcurrent(count: number): Promise<string[]> {
  // TODO: Import CdpClient and create instance
  // TODO: Use Promise.all to create all accounts concurrently
  // TODO: Return array of addresses
  // Hint: const promises = Array.from({ length: count }, () => cdp.evm.createAccount())
  //        const accounts = await Promise.all(promises)
  return [];
}

async function idempotentAccount(name: string): Promise<string | null> {
  // TODO: Use cdp.evm.getOrCreateAccount({ name })
  // TODO: Return the account address
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const count = 3;

  console.log(`Creating ${count} accounts sequentially...`);
  let start = Date.now();
  const seqAddrs = await createAccountsSequential(count);
  const seqTime = (Date.now() - start) / 1000;

  console.log(`Creating ${count} accounts concurrently...`);
  start = Date.now();
  const concAddrs = await createAccountsConcurrent(count);
  const concTime = (Date.now() - start) / 1000;

  if (seqAddrs.length > 0 && concAddrs.length > 0) {
    console.log(`\nSequential: ${seqTime.toFixed(2)}s for ${seqAddrs.length} accounts`);
    console.log(`Concurrent: ${concTime.toFixed(2)}s for ${concAddrs.length} accounts`);
    console.log(`Speedup: ${(seqTime / concTime).toFixed(1)}x`);

    console.log("\nTesting getOrCreate idempotency...");
    const addr1 = await idempotentAccount("idempotent-test");
    const addr2 = await idempotentAccount("idempotent-test");
    if (addr1 && addr2) {
      console.log(`Same address returned: ${addr1 === addr2}`);
    }
  } else {
    console.log("Exercise incomplete - implement the functions above");
  }
}

main().catch(console.error);
