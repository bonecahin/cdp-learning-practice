/**
 * Solution: x402 Payment Client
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

function parse402Response(
  statusCode: number,
  headers: Record<string, string>
): PaymentDetails | null {
  if (statusCode !== 402) return null;
  const paymentHeader = headers["X-Payment-Required"];
  if (!paymentHeader) return null;
  return JSON.parse(paymentHeader) as PaymentDetails;
}

function buildPaymentHeader(
  paymentDetails: PaymentDetails,
  payerAddress: string
): Record<string, string> | null {
  const payload = {
    payer: payerAddress,
    recipient: paymentDetails.recipient,
    amount: paymentDetails.amount,
    network: paymentDetails.network,
    asset: paymentDetails.asset,
  };
  return { "X-Payment": JSON.stringify(payload) };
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
