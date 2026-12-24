# Start the pinned Chrome DevTools MCP server and attach it to an existing Chrome
# debugger. The browser may be local or reached through FISHDEV_CHROME_DEBUG_URL.
# Do not start Chrome from this script; a human starts the debugger first.
$ErrorActionPreference = 'Stop'

$package = 'chrome-devtools-mcp@1.17.0'
$debugUrl = if ($env:FISHDEV_CHROME_DEBUG_URL) { $env:FISHDEV_CHROME_DEBUG_URL } else { 'http://127.0.0.1:9222' }

if (-not (Get-Command npx -ErrorAction SilentlyContinue)) {
    throw 'chrome-devtools-mcp: npx is required (install Node.js LTS).'
}

& npx -y $package --browser-url=$debugUrl --no-usage-statistics
exit $LASTEXITCODE
