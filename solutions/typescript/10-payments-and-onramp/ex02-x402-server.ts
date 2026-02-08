/**
 * Solution: x402 Payment Server
 * Module: 10 - Payments & Onramp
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
  const rawAmount = Math.floor(parseFloat(amountUsdc) * 1_000_000);
  return {
    version: "x402-v1",
    network: "eip155:8453", // Base mainnet
    recipient: recipientAddress,
    asset: "USDC",
    amount: String(rawAmount),
    description: "API access fee",
  };
}

function build402Response(paymentDetails: PaymentDetails): Http402Response | null {
  return {
    statusCode: 402,
    headers: { "X-Payment-Required": JSON.stringify(paymentDetails) },
    body: { error: "Payment required", details: paymentDetails },
  };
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
