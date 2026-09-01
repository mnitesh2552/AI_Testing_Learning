# Model Context Protocol Basics

Small FastMCP examples illustrating the three main MCP capability types: resources, tools, and prompts.

## Included examples

- `MCP Creation/server.py`: a `DataServer` with static and parameterised resources, an arithmetic tool, and QA-review prompt templates
- `Playwright_MCP/`: installation and usage notes for a Playwright MCP workflow

## QA relevance

MCP gives an AI client structured access to quality data and utilities instead of relying only on free-form prompts. The QA review prompt provides a minimal example of an AI-consumable test-review capability.

## Runtime notes

The server imports `fastmcp`, but this chapter has no dependency manifest or environment template. Install and client configuration should be managed in an isolated local environment.
