/**
 * Verify that the CDP Learning Platform TypeScript environment is correctly configured.
 *
 * Run: npx tsx setup/verify.ts
 */

import { existsSync, readFileSync } from "fs";
import { resolve, dirname } from "path";
import { fileURLToPath } from "url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

function checkNodeVersion(): boolean {
  const major = parseInt(process.version.slice(1).split(".")[0], 10);
  if (major < 22) {
    console.log(`  FAIL: Node.js 22+ required, found ${process.version}`);
    return false;
  }
  console.log(`  OK: Node.js ${process.version}`);
  return true;
}

async function checkPackages(): Promise<boolean> {
  const packages: [string, string][] = [
    ["@coinbase/cdp-sdk", "@coinbase/cdp-sdk"],
    ["dotenv", "dotenv"],
    ["viem", "viem"],
  ];

  let allOk = true;
  for (const [importName, packageName] of packages) {
    try {
      await import(importName);
      console.log(`  OK: ${packageName}`);
    } catch {
      console.log(`  FAIL: ${packageName} not installed`);
      allOk = false;
    }
  }

  // Optional packages (warn but don't fail)
  const optional: [string, string][] = [
    ["@coinbase/agentkit", "@coinbase/agentkit"],
    ["zod", "zod"],
  ];

  for (const [importName, packageName] of optional) {
    try {
      await import(importName);
      console.log(`  OK: ${packageName}`);
    } catch {
      console.log(`  WARN: ${packageName} not installed (optional)`);
    }
  }

  return allOk;
}

function checkEnvFile(): boolean {
  const envPath = resolve(__dirname, "..", ".env");

  if (!existsSync(envPath)) {
    console.log("  FAIL: .env file not found");
    console.log("        Run: cp setup/.env.example .env");
    return false;
  }

  const content = readFileSync(envPath, "utf-8");
  const requiredKeys = ["CDP_API_KEY_ID", "CDP_API_KEY_SECRET"];
  let allOk = true;

  for (const key of requiredKeys) {
    if (!content.includes(key)) {
      console.log(`  FAIL: ${key} not found in .env`);
      allOk = false;
    } else if (content.includes(`${key}=your_`) || !content.includes(`${key}=`)) {
      console.log(`  WARN: ${key} appears to be a placeholder`);
      allOk = false;
    } else {
      console.log(`  OK: ${key} is set`);
    }
  }

  return allOk;
}

async function checkApiConnectivity(): Promise<boolean> {
  // Load env vars
  try {
    await import("dotenv/config");
  } catch {
    // dotenv not available, skip
  }

  const apiKeyId = process.env.CDP_API_KEY_ID ?? "";
  if (!apiKeyId || apiKeyId.startsWith("your_")) {
    console.log("  SKIP: API keys not configured yet");
    return true;
  }

  try {
    const { CdpClient } = await import("@coinbase/cdp-sdk");
    const cdp = new CdpClient();
    const account = await cdp.evm.createAccount();
    if (account) {
      console.log("  OK: CDP API connection successful");
      return true;
    }
    console.log("  FAIL: CDP API returned unexpected result");
    return false;
  } catch (e) {
    console.log(`  FAIL: CDP API connection failed: ${e}`);
    return false;
  }
}

async function main() {
  console.log("Checking Node.js version...");
  const nodeOk = checkNodeVersion();

  console.log("\nChecking installed packages...");
  const pkgOk = await checkPackages();

  console.log("\nChecking environment configuration...");
  const envOk = checkEnvFile();

  console.log("\nChecking CDP API connectivity...");
  const apiOk = await checkApiConnectivity();

  console.log("");
  if (nodeOk && pkgOk) {
    console.log("TypeScript core setup is valid.");
    if (!envOk) {
      console.log("Configure your .env file to complete setup.");
    }
  } else {
    console.log("Setup has errors. Please fix the issues above.");
    process.exit(1);
  }
}

main();
