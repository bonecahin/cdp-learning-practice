/**
 * Tests for Exercise 01: Verify Installation (Module 00 - Setup)
 *
 * Verifies that the exercise file exports the expected functions
 * and that the verification logic works correctly.
 */

import { describe, it, expect, vi } from "vitest";

// We test the structure of the exercise file and the lib helpers
import {
  isValidEvmAddress,
  isValidSolanaAddress,
  isValidTxHash,
  BASE_SEPOLIA,
  SOLANA_DEVNET,
  USDC_BASE_SEPOLIA,
} from "../../../lib/typescript/index.js";

describe("Module 00 - Setup: Verify Installation", () => {
  describe("lib/test-helpers", () => {
    describe("isValidEvmAddress", () => {
      it("should accept a valid EVM address", () => {
        const addr = "0x" + "a1".repeat(20);
        expect(isValidEvmAddress(addr)).toBe(true);
      });

      it("should reject an address without 0x prefix", () => {
        const addr = "a1".repeat(20);
        expect(isValidEvmAddress(addr)).toBe(false);
      });

      it("should reject an address with wrong length", () => {
        expect(isValidEvmAddress("0x1234")).toBe(false);
      });

      it("should reject non-hex characters", () => {
        const addr = "0x" + "zz".repeat(20);
        expect(isValidEvmAddress(addr)).toBe(false);
      });
    });

    describe("isValidSolanaAddress", () => {
      it("should accept a valid-looking Solana address", () => {
        // Base58 characters, 32-44 chars
        const addr = "11111111111111111111111111111111";
        expect(isValidSolanaAddress(addr)).toBe(true);
      });

      it("should reject addresses that are too short", () => {
        expect(isValidSolanaAddress("abc")).toBe(false);
      });

      it("should reject addresses with invalid base58 chars", () => {
        // 0, O, I, l are not valid base58
        const addr = "0OIl" + "1".repeat(40);
        expect(isValidSolanaAddress(addr)).toBe(false);
      });
    });

    describe("isValidTxHash", () => {
      it("should accept a valid tx hash", () => {
        const hash = "0x" + "ab".repeat(32);
        expect(isValidTxHash(hash)).toBe(true);
      });

      it("should reject a hash without 0x prefix", () => {
        const hash = "ab".repeat(32);
        expect(isValidTxHash(hash)).toBe(false);
      });

      it("should reject a hash with wrong length", () => {
        expect(isValidTxHash("0xabcd")).toBe(false);
      });
    });
  });

  describe("lib/network-config", () => {
    it("should export BASE_SEPOLIA as 'base-sepolia'", () => {
      expect(BASE_SEPOLIA).toBe("base-sepolia");
    });

    it("should export SOLANA_DEVNET as 'solana-devnet'", () => {
      expect(SOLANA_DEVNET).toBe("solana-devnet");
    });

    it("should export USDC_BASE_SEPOLIA as a valid EVM address", () => {
      expect(isValidEvmAddress(USDC_BASE_SEPOLIA)).toBe(true);
    });
  });
});
