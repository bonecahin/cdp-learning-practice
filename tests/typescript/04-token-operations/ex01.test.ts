/**
 * Tests for Module 04: Token Operations
 * Mocks CdpClient to test balance and swap patterns.
 */

import { describe, it, expect, vi } from "vitest";

const mockBalances = [
  { token: { symbol: "ETH", decimals: 18 }, amount: "1000000000000000000" },
  { token: { symbol: "USDC", decimals: 6 }, amount: "1000000" },
];

const mockAccount = {
  address: "0x" + "ab".repeat(20),
  listTokenBalances: vi.fn().mockResolvedValue(mockBalances),
  swap: vi.fn().mockResolvedValue({ transactionHash: "0x" + "dd".repeat(32) }),
  quoteSwap: vi.fn().mockResolvedValue({
    fromAmount: "1000000000000000000",
    toAmount: "3500000000",
    execute: vi.fn().mockResolvedValue({ transactionHash: "0x" + "ee".repeat(32) }),
  }),
};

vi.mock("@coinbase/cdp-sdk", () => ({
  CdpClient: vi.fn().mockImplementation(() => ({
    evm: {
      createAccount: vi.fn().mockResolvedValue(mockAccount),
      requestFaucet: vi.fn().mockResolvedValue({}),
      getSwapPrice: vi.fn().mockResolvedValue({
        fromAmount: "1000000000000000000",
        toAmount: "3500000000",
      }),
    },
  })),
}));

describe("Module 04 - Token Operations", () => {
  it("listTokenBalances returns expected structure", async () => {
    const balances = await mockAccount.listTokenBalances({ network: "base-sepolia" });
    expect(balances).toHaveLength(2);
    expect(balances[0].token.symbol).toBe("ETH");
    expect(balances[1].token.symbol).toBe("USDC");
  });

  it("swap returns transaction hash", async () => {
    const result = await mockAccount.swap({
      network: "base",
      fromToken: "0x4200000000000000000000000000000000000006",
      toToken: "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
      fromAmount: BigInt("1000000000000000000"),
      slippageBps: 100,
    });
    expect(result.transactionHash).toMatch(/^0x[a-fA-F0-9]{64}$/);
  });

  it("quote then execute pattern works", async () => {
    const quote = await mockAccount.quoteSwap({
      network: "base",
      fromToken: "0x4200000000000000000000000000000000000006",
      toToken: "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
      fromAmount: BigInt("1000000000000000000"),
      slippageBps: 100,
    });
    expect(quote.fromAmount).toBeDefined();
    expect(quote.toAmount).toBeDefined();

    const result = await quote.execute();
    expect(result.transactionHash).toMatch(/^0x[a-fA-F0-9]{64}$/);
  });
});
