/**
 * Tests for Module 07: AgentKit Fundamentals
 * Tests AgentKit setup patterns with mocked dependencies.
 */

import { describe, it, expect, vi } from "vitest";

// Mock the agentkit module
vi.mock("@coinbase/agentkit", () => ({
  AgentKit: {
    from: vi.fn().mockResolvedValue({
      getActions: vi.fn().mockReturnValue([
        { name: "get_balance", description: "Get wallet balance" },
        { name: "transfer", description: "Transfer tokens" },
      ]),
    }),
  },
  CdpWalletProvider: {
    configureWithWallet: vi.fn().mockResolvedValue({
      getAddress: vi.fn().mockReturnValue("0x" + "ab".repeat(20)),
      getNetwork: vi.fn().mockReturnValue({ networkId: "base-sepolia" }),
    }),
  },
}));

describe("Module 07 - AgentKit Fundamentals", () => {
  it("CdpWalletProvider creates a wallet provider", async () => {
    const { CdpWalletProvider } = await import("@coinbase/agentkit");
    const provider = await CdpWalletProvider.configureWithWallet();
    expect(provider).toBeDefined();
    expect(provider.getAddress()).toMatch(/^0x[a-fA-F0-9]{40}$/);
  });

  it("AgentKit.from creates an agent with actions", async () => {
    const { AgentKit, CdpWalletProvider } = await import("@coinbase/agentkit");
    const provider = await CdpWalletProvider.configureWithWallet();
    const agentKit = await AgentKit.from({ walletProvider: provider });
    const actions = agentKit.getActions();
    expect(actions.length).toBeGreaterThan(0);
    expect(actions[0]).toHaveProperty("name");
    expect(actions[0]).toHaveProperty("description");
  });
});
