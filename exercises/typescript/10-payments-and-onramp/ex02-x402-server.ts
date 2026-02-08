/**
 * Exercise 02: x402 Payment Server
 * Module: 10 - Payments & Onramp
 *
 * Objective:
 *   Build a simple HTTP server that requires x402 stablecoin payments.
 *
 * Instructions:
 *   1. Create an endpoint that returns 402 Payment Required
 *   2. Include payment details in the response headers
 *   3. Verify payment before serving content
 *
 * Hints:
 *   - HTTP 402 is the "Payment Required" status code
 *   - Payment details go in response headers
 *   - x402 uses CAIP-2 network identifiers (e.g., eip155:8453 for Base)
 *
 * Run:
 *   npx tsx exercises/typescript/10-payments-and-onramp/ex02-x402-server.ts
 *
 * Docs:
 *   https://docs.cdp.coinbase.com/x402/welcome
 */

import "dotenv/config";

interface PaymentDetails {
  version: string;
  network: string;
  recipient: string;
  asset: string;
  amount: string;
  description: string;
}

interface Http402Response {
  statusCode: number;
  headers: Record<string, string>;
  body: { error: string; details: PaymentDetails };
}

function createPaymentDetails(
  recipientAddress: string,
  amountUsdc: string = "0.01"
): PaymentDetails | null {
  // TODO: Convert USDC amount to raw units (6 decimals):
  //   const rawAmount = Math.round(parseFloat(amountUsdc) * 1_000_000);
  // TODO: Return payment details:
  //   {
  //     version: "x402-v1",
  //     network: "eip155:8453",  // Base mainnet
  //     recipient: recipientAddress,
  //     asset: "USDC",
  //     amount: String(rawAmount),
  //     description: "API access fee",
  //   }
  return null;
}

function build402Response(paymentDetails: PaymentDetails): Http402Response | null {
  // TODO: Return {
  //   statusCode: 402,
  //   headers: { "X-Payment-Required": JSON.stringify(paymentDetails) },
  //   body: { error: "Payment required", details: paymentDetails },
  // }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const details = createPaymentDetails("0x1234567890123456789012345678901234567890");
  if (details) {
    console.log("Payment details:");
    for (const [k, v] of Object.entries(details)) {
      console.log(`  ${k}: ${v}`);
    }

    const response = build402Response(details);
    if (response) {
      console.log(`\nHTTP ${response.statusCode} response built`);
    }
  } else {
    console.log("Exercise incomplete");
  }
}

main().catch(console.error);
