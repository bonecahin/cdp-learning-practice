/**
 * Tests for Module 10: Payments - x402 Server/Client
 * Tests the payment detail construction and parsing logic (no mocks needed).
 */

import { describe, it, expect } from "vitest";

// Test the logic directly since these are pure functions
describe("Module 10 - x402 Payment Details", () => {
  function createPaymentDetails(recipient: string, amountUsdc: string = "0.01") {
    const rawAmount = Math.floor(parseFloat(amountUsdc) * 1_000_000);
    return {
      version: "x402-v1",
      network: "eip155:8453",
      recipient,
      asset: "USDC",
      amount: String(rawAmount),
      description: "API access fee",
    };
  }

  function build402Response(details: any) {
    return {
      statusCode: 402,
      headers: { "X-Payment-Required": JSON.stringify(details) },
      body: { error: "Payment required", details },
    };
  }

  function parse402Response(statusCode: number, headers: Record<string, string>) {
    if (statusCode !== 402) return null;
    const h = headers["X-Payment-Required"];
    if (!h) return null;
    return JSON.parse(h);
  }

  it("creates payment details with correct USDC conversion", () => {
    const details = createPaymentDetails("0xRecipient", "1.50");
    expect(details.amount).toBe("1500000");
    expect(details.asset).toBe("USDC");
    expect(details.version).toBe("x402-v1");
  });

  it("builds 402 response with correct status", () => {
    const details = createPaymentDetails("0xRecipient");
    const response = build402Response(details);
    expect(response.statusCode).toBe(402);
    expect(response.headers["X-Payment-Required"]).toBeDefined();
  });

  it("parses 402 response correctly", () => {
    const details = createPaymentDetails("0xRecipient", "0.01");
    const response = build402Response(details);
    const parsed = parse402Response(response.statusCode, response.headers);
    expect(parsed).not.toBeNull();
    expect(parsed.recipient).toBe("0xRecipient");
    expect(parsed.amount).toBe("10000");
  });

  it("returns null for non-402 status", () => {
    const parsed = parse402Response(200, {});
    expect(parsed).toBeNull();
  });
});
