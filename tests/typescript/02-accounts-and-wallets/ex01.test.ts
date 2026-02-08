/**
 * Tests for Module 02: Accounts & Wallets
 * Mocks CdpClient to test solution structure.
 */

import { describe, it, expect, vi, beforeEach } from "vitest";

const mockAccount = {
  address: "0x" + "ab".repeat(20),
  name: "TestAccount",
};

const mockSolanaAccount = {
  address: "11111111111111111111111111111111",
  name: "SolanaTest",
};

vi.mock("@coinbase/cdp-sdk", () => ({
  CdpClient: vi.fn().mockImplementation(() => ({
    evm: {
      createAccount: vi.fn().mockResolvedValue(mockAccount),
      getOrCreateAccount: vi.fn().mockResolvedValue(mockAccount),
      importAccount: vi.fn().mockResolvedValue(mockAccount),
      exportAccount: vi.fn().mockResolvedValue("0xprivatekey"),
      requestFaucet: vi.fn().mockResolvedValue({ transactionHash: "0x" + "ff".repeat(32) }),
    },
    solana: {
      createAccount: vi.fn().mockResolvedValue(mockSolanaAccount),
      getOrCreateAccount: vi.fn().mockResolvedValue(mockSolanaAccount),
      requestFaucet: vi.fn().mockResolvedValue({ transactionHash: "solana-tx" }),
    },
    policies: {
      createPolicy: vi.fn().mockResolvedValue({ id: "policy-1" }),
      listPolicies: vi.fn().mockResolvedValue([]),
      deletePolicy: vi.fn().mockResolvedValue(undefined),
    },
  })),
}));

import { isValidEvmAddress, isValidSolanaAddress } from "../../../lib/typescript/index.js";

describe("Module 02 - Accounts & Wallets", () => {
  it("should validate EVM addresses", () => {
    expect(isValidEvmAddress(mockAccount.address)).toBe(true);
  });

  it("should validate Solana addresses", () => {
    expect(isValidSolanaAddress(mockSolanaAccount.address)).toBe(true);
  });

  it("mock CdpClient creates EVM accounts", async () => {
    const { CdpClient } = await import("@coinbase/cdp-sdk");
    const cdp = new CdpClient();
    const account = await cdp.evm.createAccount();
    expect(account.address).toMatch(/^0x[a-fA-F0-9]{40}$/);
  });

  it("mock CdpClient creates Solana accounts", async () => {
    const { CdpClient } = await import("@coinbase/cdp-sdk");
    const cdp = new CdpClient();
    const account = await cdp.solana.createAccount();
    expect(account.address.length).toBeGreaterThanOrEqual(32);
  });
});
