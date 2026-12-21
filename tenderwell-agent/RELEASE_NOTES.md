# Release Notes

## 0.3.0

### Added

- Claude Code plugin marketplace: `.claude-plugin/marketplace.json` at the repository root (marketplace `tenderwell`) and `tenderwell-agent/.claude-plugin/plugin.json`. Install with `/plugin marketplace add Tenderwell/agents` and `/plugin install tenderwell-agent@tenderwell`. The plugin reuses `.mcp.json` and the Tenderwell skill.

### Changed

- The shared skill now checks MCP input and output schemas when moving from search results to record details, reuses results to conserve quota and distinguishes restricted fields from ordinary missing values. Standalone Gemini instructions are generated from the same skill.
- Moved the standalone `GEMINI.md` into `clients/`, generated from the skill. Removed the standalone `CLAUDE.md`, because Claude Code users get the same instructions from the plugin's skill. Removed `configs/claude-code.mcp.json`; use the plugin or `claude mcp add` instead.
- Renamed the plugin and its folder from `tenderwell-mcp` to `tenderwell-agent`, because the plugin bundles the Tenderwell skill as well as the MCP connector. The MCP server keeps the name `tenderwell`, and the skill keeps the name `tenderwell-mcp`. Codex users who installed `tenderwell-mcp` should uninstall it and install `tenderwell-agent` from the `tenderwell` marketplace.
- The `tenderwell` server in `.mcp.json` now sets `"type": "http"`, which Claude Code requires for remote servers. Codex accepts the field.

- The Codex plugin's `.mcp.json` now declares OAuth for the `tenderwell` server (`extensions["com.openai"].auth`): type `oauth` with dynamic client registration, using the Tenderwell authorization, token and registration endpoints and `https://tenderwell.com/mcp` as the resource. These URLs must match the server's discovery metadata (`/.well-known/oauth-authorization-server`) and be updated together with any backend change.
- The plugin listing now fills `interface.capabilities` in `plugin.json`: Search tenders, Read tenders, Search organizations and Read organizations.

## 0.2.0

### Added

- OAuth 2.1 sign-in guidance: the endpoint requires a signed-in Tenderwell user, and agents handle `401` responses by asking the user to reconnect instead of treating the server as unreachable.
- Pagination guidance for `searchTenders` and `searchOrganizations` using `page` and `pageSize`, including plan caps.
- Plan and usage limit guidance: access is coupled to the user's active plan, with daily search and read limits, `usage`, `notice`, and `paywall` handling.
- ChatGPT custom remote MCP setup instructions in the package README.

### Changed

- Agent instructions (`SKILL.md`, `CLAUDE.md`, `GEMINI.md`) were trimmed to rely on the MCP server's own tool schemas, which already define allowed filter fields and enum values.
- Access now follows the signed-in user's active plan instead of a default free plan.
- Removed development endpoint references; the only endpoint is `https://tenderwell.com/mcp`.

## 0.1.0 - Initial Release

Tenderwell MCP provides AI agent access to Tenderwell procurement intelligence through the Model Context Protocol.

### Added

- Codex plugin metadata for installing Tenderwell MCP from the Tenderwell marketplace.
- MCP server configuration for the hosted Tenderwell endpoint.
- Agent instructions for Codex, Claude, Claude Code, and Gemini CLI.
- Tender search and tender detail tools:
  - `searchTenders`
  - `readTender`
- Organization search and organization detail tools:
  - `searchOrganizations`
  - `readOrganization`
- Free-plan guidance for filtered or anonymized responses.
- Explicit rules for unsupported operations such as document downloads, saved searches, bookmarks, billing, account changes, and admin actions.

### Notes

- Default access uses the Tenderwell free plan.
- The hosted MCP endpoint is `https://tenderwell.com/mcp`.
- The MCP tools are read-only and do not modify Tenderwell data, user accounts, billing, or saved workspace state.
