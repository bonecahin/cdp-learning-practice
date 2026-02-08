/**
 * Pre-configured CDP client for use across exercises.
 *
 * Unlike the Python SDK which uses an async context manager,
 * the TypeScript SDK uses a simple constructor.
 */

import { CdpClient } from "@coinbase/cdp-sdk";

/**
 * Return a configured CDP client using environment variables.
 *
 * Expects the following environment variables (loaded via dotenv):
 *   CDP_API_KEY_ID: Your CDP API key ID
 *   CDP_API_KEY_SECRET: Your CDP API key secret
 *   CDP_WALLET_SECRET: Your wallet secret (for signing)
 *
 * Usage:
 *   const cdp = getCdpClient();
 *   const account = await cdp.evm.createAccount();
 */
export function getCdpClient(): CdpClient {
  return new CdpClient();
}
