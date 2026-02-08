/**
 * Tests for Module 03: Transactions & Transfers
 * Mocks CdpClient to test transfer patterns.
 */

import { describe, it, expect, vi } from "vitest";

const mockTxHash = "0x" + "aa".repeat(32);
const mockAccount = {
  address: "0x" + "ab".repeat(20),
  transfer: vi.fn().mockResolvedValue({ transactionHash: mockTxHash }),
};

vi.mock("@coinbase/cdp-sdk", () => ({
  CdpClient: vi.fn().mockImplementation(() => ({
    evm: {
      createAccount: vi.fn().mockResolvedValue(mockAccount),
      requestFaucet: vi.fn().mockResolvedValue({ transactionHash: mockTxHash }),
    },
  })),
}));

import { isValidTxHash } from "../../../lib/typescript/index.js";

describe("Module 03 - Transactions & Transfers", () => {
  it("mock faucet returns valid tx hash", async () => {
    const { CdpClient } = await import("@coinbase/cdp-sdk");
    const cdp = new CdpClient();
    const result = await cdp.evm.requestFaucet({
      address: mockAccount.address,
      network: "base-sepolia",
      token: "eth",
    });
    expect(isValidTxHash(result.transactionHash)).toBe(true);
  });

  it("mock transfer returns tx hash", async () => {
    const result = await mockAccount.transfer({
      to: "0x" + "cc".repeat(20),
      amount: BigInt("100000000000000"),
      token: "eth",
      network: "base-sepolia",
    });
    expect(result.transactionHash).toBe(mockTxHash);
  });

  it("transfer is called with correct params", () => {
    expect(mockAccount.transfer).toHaveBeenCalledWith(
      expect.objectContaining({
        token: "eth",
        network: "base-sepolia",
      })
    );
  });
});
