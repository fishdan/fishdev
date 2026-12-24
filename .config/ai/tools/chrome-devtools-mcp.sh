#!/usr/bin/env bash
# Start the pinned Chrome DevTools MCP server and attach it to an existing Chrome
# debugger. The browser may be local or reached through FISHDEV_CHROME_DEBUG_URL.
# Do not start Chrome from this script; a human starts the debugger first.
set -euo pipefail

PACKAGE="chrome-devtools-mcp@1.17.0"
DEBUG_URL="${FISHDEV_CHROME_DEBUG_URL:-http://127.0.0.1:9222}"

if ! command -v npx >/dev/null 2>&1; then
    echo "chrome-devtools-mcp: npx is required (install Node.js LTS)." >&2
    exit 1
fi

exec npx -y "$PACKAGE" --browser-url="$DEBUG_URL" --no-usage-statistics
