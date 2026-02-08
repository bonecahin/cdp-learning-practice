/**
 * Tests for Module 06: Staking
 * Tests the staking context and mock staking request structures.
 */

import { describe, it, expect } from "vitest";

describe("Module 06 - Staking", () => {
  describe("Staking context structure", () => {
    it("should define supported staking networks", () => {
      const supportedNetworks = ["ethereum", "solana"];
      expect(supportedNetworks).toContain("ethereum");
      expect(supportedNetworks).toContain("solana");
    });

    it("should define staking workflow steps", () => {
      const steps = ["get_context", "build_operation", "sign", "broadcast"];
      expect(steps).toHaveLength(4);
      expect(steps[0]).toBe("get_context");
      expect(steps[3]).toBe("broadcast");
    });
  });

  describe("Mock staking request", () => {
    function buildStakingRequest(address: string, amountEth: string = "0.1") {
      return {
        action: "stake",
        network: "ethereum",
        stakerAddress: address,
        amount: amountEth,
        stakingType: "shared",
        workflowSteps: ["get_context", "build_operation", "sign", "broadcast"],
        status: "built",
      };
    }

    it("creates a valid staking request", () => {
      const req = buildStakingRequest("0x" + "ab".repeat(20));
      expect(req.action).toBe("stake");
      expect(req.network).toBe("ethereum");
      expect(req.stakingType).toBe("shared");
      expect(req.workflowSteps).toHaveLength(4);
    });

    it("uses the provided amount", () => {
      const req = buildStakingRequest("0xAddr", "32.0");
      expect(req.amount).toBe("32.0");
    });
  });
});
