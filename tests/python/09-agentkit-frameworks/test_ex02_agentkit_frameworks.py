"""Tests for Module 09: AgentKit Frameworks - OpenAI Agents SDK.

Tests the tool format conversion logic without requiring external deps.
"""

from unittest.mock import MagicMock, patch

import pytest


def _load_solution():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "ex02_openai_agents_sdk_solution",
        "solutions/python/09-agentkit-frameworks/ex02_openai_agents_sdk.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestConvertToolsToOpenaiFormat:
    """Tests for convert_tools_to_openai_format()."""

    def test_converts_tools_to_function_defs(self):
        mock_tool = MagicMock()
        mock_tool.name = "get_balance"
        mock_tool.description = "Get wallet balance"
        mock_tool.args_schema.schema.return_value = {
            "type": "object",
            "properties": {"address": {"type": "string"}},
        }

        mod = _load_solution()
        result = mod.convert_tools_to_openai_format([mock_tool])

        assert len(result) == 1
        assert result[0]["type"] == "function"
        assert result[0]["function"]["name"] == "get_balance"
        assert result[0]["function"]["description"] == "Get wallet balance"

    def test_handles_empty_tools_list(self):
        mod = _load_solution()
        result = mod.convert_tools_to_openai_format([])
        assert result == []

    def test_handles_tool_without_args_schema(self):
        mock_tool = MagicMock(spec=["name", "description"])
        mock_tool.name = "simple_tool"
        mock_tool.description = "A simple tool"

        mod = _load_solution()
        result = mod.convert_tools_to_openai_format([mock_tool])

        assert len(result) == 1
        assert result[0]["function"]["parameters"] == {}
