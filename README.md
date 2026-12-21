# Tenderwell Agents

This repository is a monorepo for Tenderwell agent integrations.

Each top-level directory contains one integration package with the files needed by one or more AI agent runtimes. The shared goal is to expose Tenderwell procurement intelligence through MCP and runtime-specific instruction files.

## Packages

### `tenderwell-agent`

Tenderwell MCP integration for searching and reading tenders and organizations.

Supported targets:

- Codex: marketplace plugin with MCP config and a Tenderwell skill, or a direct MCP connection.
- ChatGPT: custom remote MCP connection through Plugins; setup instructions are in the package README.
- Claude Code: marketplace plugin with MCP config and the Tenderwell skill (`/plugin marketplace add Tenderwell/agents`), or a direct MCP connection.
- Claude app: custom connector.
- Gemini CLI: MCP config and standalone instructions in `tenderwell-agent/clients/GEMINI.md`.

Default MCP endpoint:

```text
https://tenderwell.com/mcp
```

See [`tenderwell-agent/README.md`](tenderwell-agent/README.md) for installation and runtime-specific setup.
