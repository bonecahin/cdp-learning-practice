/**
 * Solution: Webhook Setup
 * Module: 11 - Data API & Webhooks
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
  const config: WebhookConfig = {
    notificationUri,
    eventType,
    network,
    eventFilters: [],
  };
  if (filterAddress) {
    config.eventFilters.push({ fromAddress: filterAddress });
  }
  return config;
}

function handleWebhookPayload(payload: Record<string, unknown>): ParsedEvent | null {
  return {
    eventType: (payload.eventType ?? payload.event_type) as string,
    network: payload.network as string,
    data: (payload.data ?? {}) as Record<string, unknown>,
  };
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
