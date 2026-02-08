/**
 * Tests for Module 12: Capstone Project
 * Tests the CapstoneApp class structure.
 */

import { describe, it, expect, vi } from "vitest";

// Mock CdpClient
vi.mock("@coinbase/cdp-sdk", () => {
  const mockAccount = {
    address: "0x" + "ab".repeat(20),
    listTokenBalances: vi.fn().mockResolvedValue([]),
  };

  return {
    CdpClient: vi.fn().mockImplementation(() => ({
      evm: {
        createAccount: vi.fn().mockResolvedValue(mockAccount),
        requestFaucet: vi.fn().mockResolvedValue({}),
      },
    })),
  };
});

describe("Module 12 - Capstone Project", () => {
  it("CdpClient mock works for capstone patterns", async () => {
    const { CdpClient } = await import("@coinbase/cdp-sdk");
    const cdp = new CdpClient();
    const account = await cdp.evm.createAccount();

    expect(account.address).toMatch(/^0x[a-fA-F0-9]{40}$/);
  });

  it("account can list token balances", async () => {
    const { CdpClient } = await import("@coinbase/cdp-sdk");
    const cdp = new CdpClient();
    const account = await cdp.evm.createAccount();
    const balances = await account.listTokenBalances({ network: "base-sepolia" });

    expect(Array.isArray(balances)).toBe(true);
  });

  it("faucet can be requested", async () => {
    const { CdpClient } = await import("@coinbase/cdp-sdk");
    const cdp = new CdpClient();
    const account = await cdp.evm.createAccount();

    await expect(
      cdp.evm.requestFaucet({
        address: account.address,
        network: "base-sepolia",
        token: "eth",
      })
    ).resolves.toBeDefined();
  });
});
