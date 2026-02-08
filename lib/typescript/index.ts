/**
 * CDP Learning Platform - TypeScript Library
 *
 * Re-exports all utilities for convenient importing:
 *   import { getCdpClient, BASE_SEPOLIA, isValidEvmAddress } from "../../lib/typescript";
 */

export { getCdpClient } from "./cdp-client.js";

export {
  BASE_SEPOLIA,
  SOLANA_DEVNET,
  BASE_MAINNET,
  ETHEREUM_MAINNET,
  SOLANA_MAINNET,
  USDC_BASE_SEPOLIA,
  USDC_BASE_MAINNET,
  WETH_BASE_MAINNET,
} from "./network-config.js";

export {
  isValidEvmAddress,
  isValidSolanaAddress,
  isValidTxHash,
} from "./test-helpers.js";
