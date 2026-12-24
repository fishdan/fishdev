"""Chrome DevTools MCP stays agent-neutral, pinned, and attached to an existing debugger."""

import json
from pathlib import Path
import unittest


REPO = Path(__file__).resolve().parents[1]
MCP = REPO / ".config/ai/mcp.json"
BASH_LAUNCHER = REPO / ".config/ai/tools/chrome-devtools-mcp.sh"
PS_LAUNCHER = REPO / ".config/ai/tools/chrome-devtools-mcp.ps1"
PINNED = "chrome-devtools-mcp@1.17.0"
DEFAULT_URL = "http://127.0.0.1:9222"
DOCS = "https://github.com/ChromeDevTools/chrome-devtools-mcp"


class ChromeDevToolsMcpTests(unittest.TestCase):
    def test_mcp_definition_is_vendor_neutral_and_pinned(self):
        data = json.loads(MCP.read_text(encoding="utf-8"))
        server = data["mcpServers"]["chrome-devtools"]
        self.assertEqual(server["command"], "bash")
        self.assertEqual(server["args"], [".config/ai/tools/chrome-devtools-mcp.sh"])
        self.assertNotIn("@latest", MCP.read_text(encoding="utf-8"))
        for vendor in (".cursor", ".claude", ".gemini", ".codex", ".vscode"):
            self.assertFalse((REPO / vendor / "mcp.json").exists(), vendor)

    def test_launchers_connect_to_a_configurable_debugger_url(self):
        bash = BASH_LAUNCHER.read_text(encoding="utf-8")
        powershell = PS_LAUNCHER.read_text(encoding="utf-8")
        for text in (bash, powershell):
            self.assertIn(PINNED, text)
            self.assertIn("FISHDEV_CHROME_DEBUG_URL", text)
            self.assertIn(DEFAULT_URL, text)
            self.assertIn("--browser-url", text)
            self.assertIn("--no-usage-statistics", text)
            self.assertNotIn("@latest", text)
            self.assertNotIn("--autoConnect", text)

    def test_docs_explain_debugger_setup_and_link_mcp_documentation(self):
        readme = (REPO / "README.md").read_text(encoding="utf-8")
        shipped = (REPO / "docs/chrome-devtools-mcp.md").read_text(encoding="utf-8")
        for text in (readme, shipped):
            self.assertIn(DOCS, text)
            self.assertIn("--remote-debugging-port=9222", text)
            self.assertIn("FISHDEV_CHROME_DEBUG_URL", text)
            self.assertIn(".config/ai/mcp.json", text)
            self.assertIn(DEFAULT_URL, text)

    def test_start_ai_assesses_and_asks_before_starting_a_debugger(self):
        start = (REPO / "start.ai").read_text(encoding="utf-8")
        self.assertIn("Chrome debugger", start)
        self.assertIn("ask the human whether to start one", start)
        self.assertIn("Do not start Chrome", start)
        self.assertIn("docs/chrome-devtools-mcp.md", start)
        self.assertIn("Chrome debugger:", start)

    def test_release_ships_mcp_files(self):
        release = json.loads((REPO / ".config/ai/release.json").read_text(encoding="utf-8"))
        for path in (
            ".config/ai/mcp.json",
            ".config/ai/tools/chrome-devtools-mcp.sh",
            ".config/ai/tools/chrome-devtools-mcp.ps1",
            "docs/chrome-devtools-mcp.md",
        ):
            self.assertIn(path, release["files"])
