/**
 * Tests for Module 09: AgentKit Frameworks
 * Tests LangChain agent setup and OpenAI tool conversion patterns.
 */

import { describe, it, expect } from "vitest";

describe("Module 09 - AgentKit Frameworks", () => {
  describe("OpenAI function format conversion", () => {
    interface MockTool {
      name: string;
      description: string;
      parameters?: Record<string, unknown>;
    }

    function convertToolsToOpenaiFormat(tools: MockTool[]) {
      return tools.map((tool) => ({
        type: "function" as const,
        function: {
          name: tool.name,
          description: tool.description,
          parameters: tool.parameters ?? {},
        },
      }));
    }

    it("converts tools to OpenAI function definitions", () => {
      const tools: MockTool[] = [
        { name: "get_balance", description: "Get wallet balance" },
        {
          name: "transfer",
          description: "Transfer tokens",
          parameters: {
            type: "object",
            properties: { to: { type: "string" }, amount: { type: "string" } },
          },
        },
      ];

      const functions = convertToolsToOpenaiFormat(tools);
      expect(functions).toHaveLength(2);
      expect(functions[0].type).toBe("function");
      expect(functions[0].function.name).toBe("get_balance");
      expect(functions[1].function.parameters).toHaveProperty("properties");
    });

    it("handles empty tools list", () => {
      const functions = convertToolsToOpenaiFormat([]);
      expect(functions).toHaveLength(0);
    });

    it("defaults to empty parameters when none provided", () => {
      const tools: MockTool[] = [
        { name: "test", description: "Test tool" },
      ];
      const functions = convertToolsToOpenaiFormat(tools);
      expect(functions[0].function.parameters).toEqual({});
    });
  });
});
