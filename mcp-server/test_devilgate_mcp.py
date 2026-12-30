"""End-to-end tests for the DevilGate MCP stdio server and mission store."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

MCP_SCRIPT = Path(__file__).resolve().parent / "devilgate_mcp.py"
PANEL_HTML = Path(__file__).resolve().parent / "ui" / "dist" / "control-panel.html"


def send_rpc_sequence(data_dir: Path, messages: list[dict]) -> list[dict]:
    payload = "\n".join(json.dumps(m) for m in messages) + "\n"
    proc = subprocess.run(
        [sys.executable, str(MCP_SCRIPT), "--data-dir", str(data_dir), "--panel-html", str(PANEL_HTML)],
        input=payload,
        text=True,
        capture_output=True,
        check=True,
    )
    return [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]


class DevilGateMCPTests(unittest.TestCase):
    def test_full_mcp_lifecycle_and_persistence(self) -> None:
        self.assertTrue(PANEL_HTML.is_file(), "Build mcp-server/ui before running MCP tests")

        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp)
            responses = send_rpc_sequence(
                data_dir,
                [
                    {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}},
                    {"jsonrpc": "2.0", "method": "notifications/initialized"},
                    {"jsonrpc": "2.0", "id": 2, "method": "ping"},
                    {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
                    {"jsonrpc": "2.0", "id": 4, "method": "resources/list"},
                    {"jsonrpc": "2.0", "id": 5, "method": "resources/read", "params": {"uri": "ui://devilgate/control-panel.html"}},
                    {"jsonrpc": "2.0", "id": 6, "method": "tools/call", "params": {"name": "devilgate_open_panel", "arguments": {}}},
                    {
                        "jsonrpc": "2.0",
                        "id": 7,
                        "method": "tools/call",
                        "params": {
                            "name": "devilgate_start_mission",
                            "arguments": {
                                "title": "Audit activation Couturart",
                                "goal": "Identifier pourquoi <1% des inscrits passent à l'action",
                                "project": "Couturart",
                                "lead_agent": "cto",
                                "agents": ["data", "ux"],
                            },
                        },
                    },
                    {
                        "jsonrpc": "2.0",
                        "id": 8,
                        "method": "tools/call",
                        "params": {
                            "name": "devilgate_update_agent",
                            "arguments": {
                                "agent_id": "devilgate-data",
                                "status": "working",
                                "task": "Reconstruction funnel SQL lecture seule",
                                "summary": "72% de chute avant le 1er client",
                            },
                        },
                    },
                    {
                        "jsonrpc": "2.0",
                        "id": 9,
                        "method": "tools/call",
                        "params": {
                            "name": "devilgate_record_handoff",
                            "arguments": {
                                "from_agent": "data",
                                "to_agent": "ux",
                                "title": "Fuite P0 sur écran post-inscription",
                                "facts": ["72/100 inscrits n'ont créé aucun client"],
                                "hypotheses": ["Écran vide sans atelier exemple"],
                                "next_actions": ["Maquetter onboarding guidé"],
                            },
                        },
                    },
                    {
                        "jsonrpc": "2.0",
                        "id": 10,
                        "method": "tools/call",
                        "params": {
                            "name": "devilgate_app_set_gate",
                            "arguments": {"gate": "red_team", "status": "approved", "note": "Cible validée"},
                        },
                    },
                    {
                        "jsonrpc": "2.0",
                        "id": 11,
                        "method": "tools/call",
                        "params": {
                            "name": "devilgate_log_proof",
                            "arguments": {
                                "command": "python3 agent-team/check.py",
                                "status": "pass",
                                "summary": "16 rôles, 38 skills, 16 routes validés",
                                "agent_id": "qa",
                            },
                        },
                    },
                ],
            )

            by_id = {r["id"]: r["result"] for r in responses}
            self.assertEqual(by_id[1]["serverInfo"]["name"], "devilgate-control")
            self.assertEqual(by_id[2], {})

            # Verify open_panel entrypoints & app-only visibility
            tools_by_name = {t["name"]: t for t in by_id[3]["tools"]}
            panel_meta = tools_by_name["devilgate_open_panel"]["_meta"]
            self.assertEqual(panel_meta["ui"]["resourceUri"], "ui://devilgate/control-panel.html")
            ep_types = {ep["type"] for ep in panel_meta["com.google.antigravity/ui"]["entrypoints"]}
            self.assertEqual(ep_types, {"aux_pane", "global"})
            self.assertEqual(tools_by_name["devilgate_app_set_gate"]["_meta"]["ui"]["visibility"], ["app"])

            # Verify resource MIME type & single-file HTML payload
            res_entry = by_id[4]["resources"][0]
            self.assertEqual(res_entry["mimeType"], "text/html;profile=mcp-app")
            html_content = by_id[5]["contents"][0]["text"]
            self.assertIn("DevilGate Control Panel", html_content)
            self.assertLess(len(html_content.encode("utf-8")), 1024 * 1024)

            # Empty state on initial open_panel({})
            self.assertIsNone(by_id[6]["structuredContent"]["mission"])
            self.assertEqual(len(by_id[6]["structuredContent"]["default_agents"]), 16)

            # Verify mission state, gate auto-unlock, handoff, proof
            snap = by_id[11]["structuredContent"]
            mission = snap["mission"]
            self.assertEqual(mission["project"], "Couturart")
            agents_map = {a["id"]: a for a in mission["agents"]}
            self.assertEqual(agents_map["data"]["status"], "working")
            gates_map = {g["id"]: g for g in mission["gates"]}
            self.assertEqual(gates_map["red_team"]["status"], "approved")
            self.assertEqual(gates_map["mockup"]["status"], "pending")
            self.assertEqual(len(mission["handoffs"]), 1)
            self.assertEqual(len(mission["proofs"]), 1)

            # Verify persistence across a brand new server process
            reloaded = send_rpc_sequence(
                data_dir,
                [
                    {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                    {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "devilgate_get_state", "arguments": {}}},
                ],
            )
            reloaded_mission = reloaded[1]["result"]["structuredContent"]["mission"]
            self.assertEqual(reloaded_mission["id"], mission["id"])
            self.assertEqual(len(reloaded_mission["handoffs"]), 1)


if __name__ == "__main__":
    unittest.main()
