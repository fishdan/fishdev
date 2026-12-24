# Tasks: Agent-neutral Chrome DevTools MCP

**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

## Specification and design

- [x] **T001** Record the problem, user stories, acceptance cases, and scope in this specification.
- [x] **T002** Record the MCP config location, debugger URL contract, pin, launcher, and release decisions in the plan.

## US1 — Shared MCP definition (P1)

- [x] **T003** Add failing tests for the agent-neutral MCP file, pinned package, configurable debugger URL, and absence of vendor MCP directories.
- [x] **T004** Add `.config/ai/mcp.json` and the Bash and PowerShell launchers that connect to an existing Chrome debugger.

## US2 — Human-started Chrome debugger (P1)

- [x] **T005** Document Chrome debugger startup, MCP registration, `FISHDEV_CHROME_DEBUG_URL`, and the official MCP documentation link in the README and in shipped `docs/chrome-devtools-mcp.md`.

## US3 — Startup assessment (P2)

- [x] **T006** Update `start.ai` so the agent assesses whether a Chrome debugger might help and asks before starting one. Add the result to the startup response.

## Closeout

- [x] **T007** Ship the new files, bump the release to `v0.5.1`, regenerate digests, run tests and verification, and record the outcome in `.config/ai/progress.ai`.
