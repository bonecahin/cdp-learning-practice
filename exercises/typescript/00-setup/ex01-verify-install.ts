/**
 * Exercise 01: Verify Installation
 * Module: 00 - Setup
 *
 * Objective:
 *   Verify that all required TypeScript packages are installed.
 *
 * Run:
 *   npx tsx exercises/typescript/00-setup/ex01-verify-install.ts
 */

export function verifyCdpSdk(): boolean {
  // TODO: require("@coinbase/cdp-sdk") and return true if it succeeds
  try {
    // Your code here
    return false;
  } catch {
    return false;
  }
}

export function verifyDotenv(): boolean {
  // TODO: require("dotenv") and return true
  try {
    // Your code here
    return false;
  } catch {
    return false;
  }
}

export function verifyViem(): boolean {
  // TODO: require("viem") and return true
  try {
    // Your code here
    return false;
  } catch {
    return false;
  }
}

// --- DO NOT MODIFY BELOW ---
export async function main() {
  const results: Record<string, boolean> = {
    "@coinbase/cdp-sdk": verifyCdpSdk(),
    dotenv: verifyDotenv(),
    viem: verifyViem(),
  };

  console.log("Package Verification Results:");
  console.log("-".repeat(40));
  let allOk = true;
  for (const [pkg, ok] of Object.entries(results)) {
    const status = ok ? "OK" : "MISSING";
    console.log(`  ${pkg}: ${status}`);
    if (!ok) allOk = false;
  }
  console.log("-".repeat(40));
  if (allOk) {
    console.log("All packages installed successfully!");
  } else {
    console.log("Some packages are missing. Run: npm install");
    process.exit(1);
  }
}

main();
