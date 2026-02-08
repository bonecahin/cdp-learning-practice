/**
 * Tests for Module 11: Webhook Setup
 * Tests webhook configuration building and payload handling.
 */

import { describe, it, expect } from "vitest";

// Replicate the solution logic for testing
function buildWebhookConfig(
  notificationUri: string,
  eventType: string,
  network: string = "base-mainnet",
  filterAddress?: string
) {
  const config: any = { notificationUri, eventType, network, eventFilters: [] };
  if (filterAddress) {
    config.eventFilters.push({ fromAddress: filterAddress });
  }
  return config;
}

function handleWebhookPayload(payload: Record<string, any>) {
  return {
    eventType: payload.eventType ?? payload.event_type,
    network: payload.network,
    data: payload.data ?? {},
  };
}

describe("Module 11 - Webhook Setup", () => {
  it("builds config with filter address", () => {
    const config = buildWebhookConfig(
      "https://example.com/hook",
      "erc20_transfer",
      "base-mainnet",
      "0xFilterAddr"
    );
    expect(config.notificationUri).toBe("https://example.com/hook");
    expect(config.eventType).toBe("erc20_transfer");
    expect(config.eventFilters).toHaveLength(1);
    expect(config.eventFilters[0].fromAddress).toBe("0xFilterAddr");
  });

  it("builds config without filter address", () => {
    const config = buildWebhookConfig("https://example.com/hook", "erc20_transfer");
    expect(config.eventFilters).toHaveLength(0);
  });

  it("handles webhook payload with snake_case keys", () => {
    const result = handleWebhookPayload({
      event_type: "erc20_transfer",
      network: "base-mainnet",
      data: { from: "0xA", to: "0xB" },
    });
    expect(result.eventType).toBe("erc20_transfer");
    expect(result.network).toBe("base-mainnet");
    expect(result.data).toHaveProperty("from");
  });

  it("handles webhook payload with camelCase keys", () => {
    const result = handleWebhookPayload({
      eventType: "wallet_activity",
      network: "base-mainnet",
      data: {},
    });
    expect(result.eventType).toBe("wallet_activity");
  });
});
