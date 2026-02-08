/**
 * Exercise 03: x402 Payment Client
 * Module: 10 - Payments & Onramp
 *
 * Objective:
 *   Build a client that handles x402 payment requests and pays for API access.
 *
 * Instructions:
 *   1. Make an HTTP request to an x402-enabled endpoint
 *   2. Parse the 402 response to extract payment details
 *   3. Build a payment payload to send with the retry request
 *
 * Hints:
 *   - Check for HTTP 402 status code
 *   - Parse X-Payment-Required header for payment details
 *   - AgentKit's httpActionProvider handles this automatically
 *
 * Run:
 *   npx tsx exercises/typescript/10-payments-and-onramp/ex03-x402-client.ts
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

function parse402Response(
  statusCode: number,
  headers: Record<string, string>
): PaymentDetails | null {
  // TODO: Check if statusCode === 402
  // TODO: Parse the "X-Payment-Required" header as JSON:
  //   const details: PaymentDetails = JSON.parse(headers["X-Payment-Required"]);
  // TODO: Return the parsed payment details
  // TODO: Return null if not a 402 response
  return null;
}

function buildPaymentHeader(
  paymentDetails: PaymentDetails,
  payerAddress: string
): Record<string, string> | null {
  // TODO: Build payment payload:
  //   const payload = {
  //     payer: payerAddress,
  //     recipient: paymentDetails.recipient,
  //     amount: paymentDetails.amount,
  //     network: paymentDetails.network,
  //     asset: paymentDetails.asset,
  //   };
  // TODO: Return { "X-Payment": JSON.stringify(payload) }
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  // Simulate a 402 response
  const mockHeaders: Record<string, string> = {
    "X-Payment-Required": JSON.stringify({
      version: "x402-v1",
      network: "eip155:8453",
      recipient: "0xRecipient",
      asset: "USDC",
      amount: "10000",
      description: "API access",
    }),
  };

  const details = parse402Response(402, mockHeaders);
  if (details) {
    console.log(`Payment required: ${details.amount} ${details.asset}`);
    const header = buildPaymentHeader(details, "0xMyAddress");
    if (header) {
      console.log(`Payment header built: ${JSON.stringify(Object.keys(header))}`);
    }
  } else {
    console.log("Exercise incomplete");
  }
}

main().catch(console.error);
