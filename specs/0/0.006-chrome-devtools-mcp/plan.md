# Implementation Plan: Agent-neutral Chrome DevTools MCP

**Branch**: `specs/0.006-chrome-devtools-mcp` | **Date**: 2026-12-24 | **Spec**: [spec.md](spec.md)

## Summary

Record one Chrome DevTools MCP server under `.config/ai/`, launch it against a configurable existing Chrome debugger URL, document how to start that debugger in the README, and require `start.ai` to assess and ask before starting one.

## Current context

- `start.ai` allows MCP use but has no Chrome debugger step.
- No MCP configuration exists in the repository.
- Vendor directories are forbidden except as pointers to `.config/ai/`.
- `start.ai`, `fishdev-init.md`, and related files are shipped; changing them requires a new release ID.

## Design decisions

1. **Authoritative config.** `.config/ai/mcp.json` uses the common `mcpServers` object. Agents that cannot load that path are given the same command in the README and in `docs/chrome-devtools-mcp.md`.
2. **Connect, do not launch.** The server runs with `--browser-url` so it attaches to Chrome that a human already started. That matches "a chrome browser running somewhere" and avoids a second hidden browser profile.
3. **Configurable URL.** Default `http://127.0.0.1:9222`. Launchers read `FISHDEV_CHROME_DEBUG_URL` so the browser can be on another host or forwarded port.
4. **Pinned package.** `chrome-devtools-mcp@1.17.0`, published 2026-12-17, meets the 7-day cooldown on 2026-12-24. Official docs use `@latest`; FishDev pins instead.
5. **Launchers.** `.config/ai/tools/chrome-devtools-mcp.sh` and `.ps1` start `npx` with the pinned package, `--browser-url`, and `--no-usage-statistics`. `.config/ai/mcp.json` invokes the Bash launcher for Unix-like agents; Windows users run the PowerShell launcher or the equivalent `npx` command from the docs.
6. **Shipped docs.** Adopter projects receive `start.ai` but not FishDev's README, so the setup guide is also shipped as `docs/chrome-devtools-mcp.md`. The FishDev README still contains the human setup instructions and the documentation link.
7. **Startup behavior.** After stack and spec review, the agent assesses usefulness. Ask only when a debugger might help. Never start Chrome or MCP without agreement.
8. **Release.** Bump to `v0.5.1` and regenerate digests. Do not tag in this change.

Official sources: [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp), [configuration](https://developer.chrome.com/docs/devtools/agents/get-started/configuration), [advanced usage](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/advanced-usage.md).

## Constitution check

- **Spec-driven**: This spec and [tasks.md](tasks.md) precede implementation.
- **AI neutrality**: Config and launchers live under `.config/ai/`. No vendor MCP files.
- **Security**: Remote debugging is opt-in, uses a dedicated profile, and starts only after the human agrees. Usage statistics are disabled.
- **Testing**: Fixture tests check the MCP file, launchers, README, shipped docs, and `start.ai`. Local and CI verification still run.
- **Narrow scope**: No release tag, no vendor plugin install, no change to FishDev's inapplicable browser verification step.

## Delivery sequence

1. Write the spec, plan, and tasks.
2. Add MCP config, launchers, and shipped setup docs.
3. Update `start.ai`, README, `fishdev-init.md`, and the shipped file list.
4. Bump the release, add tests, run verification, and record progress.

## Validation gates

- `python3 -m unittest discover -s tests`
- `python3 .config/ai/tools/fishdev.py verify`
- `python3 .config/ai/tools/release.py check`
- `bash -n` on the new shell launcher
