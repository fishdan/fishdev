# Chrome DevTools MCP

FishDev connects any MCP-capable agent to a Chrome browser that is already running. The authoritative server definition is [`.config/ai/mcp.json`](../.config/ai/mcp.json). Vendor plugin installs are optional extras; they are not required.

Official documentation: [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) and [Chrome DevTools for agents](https://developer.chrome.com/docs/devtools/agents/get-started).

## What you need

- Node.js LTS and `npx`
- Google Chrome, current stable
- A Chrome window started with remote debugging

The MCP server attaches to that debugger. It does not start Chrome itself.

## Start the Chrome debugger

Close other Chrome windows first. Use a dedicated user-data directory so the debugging session does not open your regular profile.

Linux:

```bash
google-chrome --remote-debugging-port=9222 --user-data-dir=/tmp/chrome-profile-stable
```

macOS:

```bash
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=9222 --user-data-dir=/tmp/chrome-profile-stable
```

Windows:

```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="$env:TEMP\chrome-profile-stable"
```

The default debugger URL is `http://127.0.0.1:9222`. If Chrome is running on another host or port, set `FISHDEV_CHROME_DEBUG_URL` to that debugger URL, for example `http://192.168.1.10:9222`.

Opening a remote debugging port lets other programs on that machine control the browser. Do not use this profile for sensitive browsing.

## Register the MCP server

Point the agent at `.config/ai/mcp.json`. That file starts:

```bash
bash .config/ai/tools/chrome-devtools-mcp.sh
```

The launcher runs the pinned package `chrome-devtools-mcp@1.17.0` with `--browser-url` set from `FISHDEV_CHROME_DEBUG_URL`, or from the default URL above.

On Windows, register this command instead:

```powershell
powershell -File .config/ai/tools/chrome-devtools-mcp.ps1
```

Any MCP client can also run the same `npx` command directly:

```bash
npx -y chrome-devtools-mcp@1.17.0 --browser-url=http://127.0.0.1:9222 --no-usage-statistics
```

Replace the URL when Chrome is not on the default local port.

## Agent startup

At the start of a session, the agent reads `start.ai`, decides whether a Chrome debugger might help, and asks before starting one. The agent must not start Chrome or the MCP connection until you agree.
