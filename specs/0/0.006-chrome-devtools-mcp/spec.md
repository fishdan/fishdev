# Feature Specification: Agent-neutral Chrome DevTools MCP

**Feature Branch**: `specs/0.006-chrome-devtools-mcp`

**Created**: 2026-12-24

**Status**: Implemented (release `v0.5.1` not yet tagged; native Windows launcher not yet run)

## Problem

FishDev agents have no shared way to inspect a live Chrome browser. Chrome DevTools MCP can do that work, but official setup guides are written per agent (Cursor, Claude, Gemini, and others). Putting the server only in a vendor directory would violate FishDev's AI-agnostic rule. Agents also have no startup instruction to decide whether a Chrome debugger would help, or to ask before starting one.

## Scope and boundaries

Add a vendor-neutral Chrome DevTools MCP definition under `.config/ai/` so any MCP-capable agent can connect to a Chrome instance that is already running, locally or at another reachable debugger URL. Document how to start that Chrome debugger and link the official MCP documentation from the README. Teach `start.ai` to assess whether a Chrome debugger might help and to ask the human before starting one.

This work does not install a vendor plugin, write `.cursor/`, `.claude/`, `.gemini/`, or `.codex/` MCP files, auto-start Chrome, or make browser verification required for non-web projects. FishDev itself still has no browser UI.

## User scenarios and acceptance

### US1 — Shared MCP definition (P1)

As a developer using any MCP-capable agent, I can point that agent at one FishDev file and connect it to a Chrome browser that is already running somewhere.

**Independent test**: Read `.config/ai/mcp.json` and the launcher scripts. Confirm the server command is agent-neutral, the package version is pinned, and the connection target is a debugger URL rather than a vendor-specific browser launch.

1. Given a FishDev repository, when an agent looks for Chrome DevTools MCP setup, then the authoritative definition lives under `.config/ai/` and no vendor MCP directory is required.
2. Given Chrome is already listening for remote debugging, when the MCP server starts, then it connects to that instance through a configurable debugger URL. The default is `http://127.0.0.1:9222`. `FISHDEV_CHROME_DEBUG_URL` overrides the default so the browser can run on another host or port.
3. Given the MCP package, when the server is launched, then it uses a recorded `chrome-devtools-mcp` version rather than a floating `@latest` tag.

### US2 — Human-started Chrome debugger (P1)

As a developer, I can start Chrome with remote debugging using README instructions, then let an agent attach to it.

**Independent test**: Follow the README on Linux far enough to confirm the documented Chrome command, debugger URL, MCP registration steps, and documentation link are present and consistent with `.config/ai/mcp.json`.

1. Given the README, when a developer looks for Chrome DevTools setup, then it explains how to start Chrome with a remote debugging port and a dedicated user-data directory on Linux, macOS, and Windows.
2. Given the README, when a developer looks for MCP documentation, then it links the official Chrome DevTools MCP documentation.
3. Given a remote or forwarded debugger, when the developer sets `FISHDEV_CHROME_DEBUG_URL`, then the README shows that URL as the MCP connection target.

### US3 — Startup assessment (P2)

As a developer starting an agent session, the agent decides whether a Chrome debugger might help and asks before starting one.

**Independent test**: Read `start.ai` and confirm the startup sequence includes the assessment, the ask, and a prohibition on starting Chrome or the MCP connection without agreement.

1. Given session startup, when the agent has identified the stack and active work, then it assesses whether a Chrome debugger might help.
2. Given that a debugger might help, when the agent finishes the assessment, then it asks the human whether to start one and waits for the answer.
3. Given that a debugger is not useful, when the agent finishes the assessment, then it does not ask to start one and continues the normal startup response.

## Functional requirements

- **FR-001**: The Chrome DevTools MCP definition MUST live under `.config/ai/` and MUST use the common `mcpServers` shape so any MCP client can load it.
- **FR-002**: The MCP server MUST connect to an existing Chrome debugger with `--browser-url`. It MUST NOT require a vendor-specific plugin.
- **FR-003**: The debugger URL MUST be configurable. The default MUST be `http://127.0.0.1:9222`. Launchers MUST honor `FISHDEV_CHROME_DEBUG_URL`.
- **FR-004**: The `chrome-devtools-mcp` package MUST be pinned to one recorded version.
- **FR-005**: The README MUST explain how to start the Chrome debugger and MUST link the official MCP documentation.
- **FR-006**: `start.ai` MUST require an assessment of whether a Chrome debugger might help, and MUST require asking the human before starting one.
- **FR-007**: Vendor-specific directories MUST remain pointers or absent. Durable MCP setup MUST stay under `.config/ai/`.
- **FR-008**: Because `start.ai` and related files are shipped, the FishDev release ID MUST change and generated digests MUST be regenerated.

## Out of scope

- Cutting or tagging the new release
- Installing Chrome, Node.js, or a vendor MCP plugin
- Making FishDev's own verification profile use a browser
- Auto-connecting through `chrome://inspect` (`--autoConnect`)
- Pinning Chrome DevTools MCP transitive npm dependencies
