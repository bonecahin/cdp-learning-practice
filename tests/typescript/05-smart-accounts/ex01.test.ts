/**
 * Tests for Module 05: Smart Accounts
 * Mocks CdpClient to test smart account patterns.
 */

import { describe, it, expect, vi } from "vitest";

const mockOwner = { address: ("0x" + "aa".repeat(20)) as `0x${string}` };
const mockSmartAccount = {
  address: ("0x" + "bb".repeat(20)) as `0x${string}`,
  waitForUserOperation: vi.fn().mockResolvedValue({ status: "complete" }),
} as any;

vi.mock("@coinbase/cdp-sdk", () => ({
  CdpClient: vi.fn().mockImplementation(() => ({
    evm: {
      createAccount: vi.fn().mockResolvedValue(mockOwner),
      createSmartAccount: vi.fn().mockResolvedValue(mockSmartAccount),
      getOrCreateSmartAccount: vi.fn().mockResolvedValue(mockSmartAccount),
      sendUserOperation: vi.fn().mockResolvedValue({
        userOpHash: "0x" + "cc".repeat(32),
      }),
    },
  })),
}));

describe("Module 05 - Smart Accounts", () => {
  it("creates smart account with different address than owner", async () => {
    const { CdpClient } = await import("@coinbase/cdp-sdk");
    const cdp = new CdpClient();
    const owner = await cdp.evm.createAccount();
    const smart = await cdp.evm.createSmartAccount({ owner });
    expect(smart.address).not.toBe(owner.address);
  });

  it("sendUserOperation returns userOpHash", async () => {
    const { CdpClient } = await import("@coinbase/cdp-sdk");
    const cdp = new CdpClient();
    const result = await cdp.evm.sendUserOperation({
      smartAccount: mockSmartAccount,
      network: "base-sepolia",
      calls: [{ to: ("0x" + "dd".repeat(20)) as `0x${string}`, value: BigInt(0), data: "0x" as `0x${string}` }],
    });
    expect(result.userOpHash).toMatch(/^0x[a-fA-F0-9]{64}$/);
  });

  it("waitForUserOperation returns status", async () => {
    const receipt = await mockSmartAccount.waitForUserOperation({
      userOpHash: "0x" + "cc".repeat(32),
    });
    expect(receipt.status).toBe("complete");
  });
});
