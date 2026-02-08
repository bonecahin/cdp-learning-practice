/** Solution: Exercise 01 - Verify Installation */

export function verifyCdpSdk(): boolean {
  try {
    require("@coinbase/cdp-sdk");
    return true;
  } catch {
    return false;
  }
}

export function verifyDotenv(): boolean {
  try {
    require("dotenv");
    return true;
  } catch {
    return false;
  }
}

export function verifyViem(): boolean {
  try {
    require("viem");
    return true;
  } catch {
    return false;
  }
}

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
