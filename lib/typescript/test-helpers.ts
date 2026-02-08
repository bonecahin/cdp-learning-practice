/**
 * Common test utilities for exercise validation.
 *
 * Mirrors the Python lib/test_helpers.py for consistency.
 */

/**
 * Check if a string is a valid EVM address format.
 * Must start with "0x" and be 42 hex characters total.
 */
export function isValidEvmAddress(address: string): boolean {
  if (typeof address !== "string") return false;
  if (!address.startsWith("0x")) return false;
  if (address.length !== 42) return false;
  return /^0x[0-9a-fA-F]{40}$/.test(address);
}

/**
 * Check if a string looks like a valid Solana address.
 * Solana addresses are base58-encoded and 32-44 characters long.
 */
export function isValidSolanaAddress(address: string): boolean {
  if (typeof address !== "string") return false;
  if (address.length < 32 || address.length > 44) return false;
  return /^[1-9A-HJ-NP-Za-km-z]+$/.test(address);
}

/**
 * Check if a string is a valid EVM transaction hash.
 * Must start with "0x" and be 66 hex characters total.
 */
export function isValidTxHash(txHash: string): boolean {
  if (typeof txHash !== "string") return false;
  if (!txHash.startsWith("0x")) return false;
  if (txHash.length !== 66) return false;
  return /^0x[0-9a-fA-F]{64}$/.test(txHash);
}
