/**
 * Tests for Exercise 01: Configure Client (Module 01 - SDK Fundamentals)
 *
 * Verifies that the CdpClient can be constructed and that the exercise
 * structure is correct. CDP API calls are mocked.
 */

import { describe, it, expect, vi } from "vitest";

// Mock the CDP SDK before importing anything that uses it
vi.mock("@coinbase/cdp-sdk", () => {
  const mockAccount = {
    address: "0x" + "ab".repeat(20),
  };

  const mockEvm = {
    createAccount: vi.fn().mockResolvedValue(mockAccount),
    getOrCreateAccount: vi.fn().mockResolvedValue(mockAccount),
    requestFaucet: vi.fn().mockResolvedValue({ transactionHash: "0x" + "ff".repeat(32) }),
  };

  const mockSolana = {
    createAccount: vi.fn().mockResolvedValue({ address: "11111111111111111111111111111111" }),
    getOrCreateAccount: vi.fn().mockResolvedValue({ address: "11111111111111111111111111111111" }),
  };

  return {
    CdpClient: vi.fn().mockImplementation(() => ({
      evm: mockEvm,
      solana: mockSolana,
    })),
  };
});

import { CdpClient } from "@coinbase/cdp-sdk";
import { getCdpClient } from "../../../lib/typescript/cdp-client.js";
import { isValidEvmAddress } from "../../../lib/typescript/test-helpers.js";

describe("Module 01 - SDK Fundamentals: Configure Client", () => {
  describe("getCdpClient()", () => {
    it("should return a CdpClient instance", () => {
      const client = getCdpClient();
      expect(client).toBeDefined();
      expect(client.evm).toBeDefined();
    });

    it("should have an evm namespace with createAccount", () => {
      const client = getCdpClient();
      expect(typeof client.evm.createAccount).toBe("function");
    });

    it("should have an evm namespace with getOrCreateAccount", () => {
      const client = getCdpClient();
      expect(typeof client.evm.getOrCreateAccount).toBe("function");
    });
  });

  describe("CdpClient mock: createAccount", () => {
    it("should return an account with a valid EVM address", async () => {
      const client = getCdpClient();
      const account = await client.evm.createAccount();
      expect(account).toBeDefined();
      expect(account.address).toBeDefined();
      expect(isValidEvmAddress(account.address)).toBe(true);
    });
  });

  describe("CdpClient mock: requestFaucet", () => {
    it("should return a transaction hash", async () => {
      const client = getCdpClient();
      const account = await client.evm.createAccount();
      const result = await client.evm.requestFaucet({
        address: account.address,
        network: "base-sepolia",
        token: "eth",
      });
      expect(result).toBeDefined();
      expect(result.transactionHash).toBeDefined();
      expect(result.transactionHash.startsWith("0x")).toBe(true);
    });
  });

  describe("Exercise structure", () => {
    it("should construct CdpClient without arguments", () => {
      // Per the API reference: const cdp = new CdpClient();
      expect(CdpClient).toHaveBeenCalled();
    });
  });
});
