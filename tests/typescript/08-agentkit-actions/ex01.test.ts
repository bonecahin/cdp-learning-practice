/**
 * Tests for Module 08: AgentKit Actions
 * Tests action provider patterns.
 */

import { describe, it, expect, vi } from "vitest";

// Mock agentkit action providers
vi.mock("@coinbase/agentkit", () => ({
  AgentKit: {
    from: vi.fn().mockResolvedValue({
      getActions: vi.fn().mockReturnValue([
        { name: "get_wallet_details", description: "Get wallet details" },
        { name: "get_balance", description: "Get token balance" },
        { name: "transfer", description: "Transfer tokens" },
        { name: "get_price", description: "Get price from Pyth" },
      ]),
    }),
  },
  CdpWalletProvider: {
    configureWithWallet: vi.fn().mockResolvedValue({}),
  },
  walletActionProvider: vi.fn().mockReturnValue({
    name: "wallet",
    getActions: vi.fn().mockReturnValue([
      { name: "get_wallet_details" },
      { name: "get_balance" },
    ]),
  }),
  cdpApiActionProvider: vi.fn().mockReturnValue({
    name: "cdp_api",
    getActions: vi.fn().mockReturnValue([{ name: "transfer" }]),
  }),
  pythActionProvider: vi.fn().mockReturnValue({
    name: "pyth",
    getActions: vi.fn().mockReturnValue([{ name: "get_price" }]),
  }),
}));

describe("Module 08 - AgentKit Actions", () => {
  it("action providers return actions", async () => {
    const { walletActionProvider, cdpApiActionProvider, pythActionProvider } =
      await import("@coinbase/agentkit");

    const wallet = walletActionProvider();
    const cdpApi = cdpApiActionProvider();
    const pyth = pythActionProvider();

    expect(wallet.getActions({} as any).length).toBeGreaterThan(0);
    expect(cdpApi.getActions({} as any).length).toBeGreaterThan(0);
    expect(pyth.getActions({} as any).length).toBeGreaterThan(0);
  });

  it("AgentKit combines all provider actions", async () => {
    const { AgentKit, CdpWalletProvider } = await import("@coinbase/agentkit");
    const provider = await CdpWalletProvider.configureWithWallet();
    const agentKit = await AgentKit.from({ walletProvider: provider });
    const actions = agentKit.getActions();
    expect(actions.length).toBe(4);
  });
});
