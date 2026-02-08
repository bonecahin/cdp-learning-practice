/**
 * Exercise 03: Webhook Setup
 * Module: 11 - Data API & Webhooks
 *
 * Objective:
 *   Understand webhook configuration for real-time blockchain event notifications.
 *
 * Instructions:
 *   1. Build a webhook configuration payload
 *   2. Understand event types and filters
 *   3. Build a webhook receiver handler
 *
 * Hints:
 *   - Webhook event types: ERC20_TRANSFER, ERC721_TRANSFER, WALLET_ACTIVITY
 *   - Webhooks send POST requests to your notificationUri
 *   - Always respond with 200 quickly and process async
 *
 * Run:
 *   npx tsx exercises/typescript/11-data-api-and-webhooks/ex03-webhook-setup.ts
 *
 * Docs:
 *   https://docs.cdp.coinbase.com/data/get-started/overview
 */

import "dotenv/config";

interface WebhookConfig {
  notificationUri: string;
  eventType: string;
  network: string;
  eventFilters: Array<{ fromAddress: string }>;
}

interface ParsedEvent {
  eventType: string;
  network: string;
  data: Record<string, unknown>;
}

function buildWebhookConfig(
  notificationUri: string,
  eventType: string,
  network: string = "base-mainnet",
  filterAddress?: string
): WebhookConfig | null {
  // TODO: Build config object:
  //   return {
  //     notificationUri,
  //     eventType,
  //     network,
  //     eventFilters: filterAddress ? [{ fromAddress: filterAddress }] : [],
  //   };
  return null;
}

function handleWebhookPayload(payload: Record<string, unknown>): ParsedEvent | null {
  // TODO: Extract event type, network, and event-specific data from payload:
  //   return {
  //     eventType: payload.eventType as string,
  //     network: payload.network as string,
  //     data: payload.data as Record<string, unknown>,
  //   };
  return null;
}

// --- DO NOT MODIFY BELOW ---
async function main() {
  const config = buildWebhookConfig(
    "https://my-app.com/webhooks/cdp",
    "erc20_transfer",
    "base-mainnet",
    "0x1234567890123456789012345678901234567890"
  );
  if (config) {
    console.log("Webhook config:");
    console.log(JSON.stringify(config, null, 2));
  }

  // Test with mock payload
  const mockPayload = {
    eventType: "erc20_transfer",
    network: "base-mainnet",
    data: {
      from: "0xSender",
      to: "0xReceiver",
      token: "USDC",
      amount: "1000000",
    },
  };
  const result = handleWebhookPayload(mockPayload);
  if (result) {
    console.log(`\nParsed event: ${result.eventType}`);
  }
}

main().catch(console.error);
