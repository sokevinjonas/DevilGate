#!/usr/bin/env python3
"""DevilGate MCP Server — persistent multi-agent state, 4 Iron Gates, handoffs, proofs, and Control Panel MCP App."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import tempfile
import uuid
from typing import Any

APP_URI = "ui://devilgate/control-panel.html"
APP_MIME = "text/html;profile=mcp-app"
SERVER_NAME = "devilgate-control"
SERVER_VERSION = "4.0.0"

VALID_AGENT_STATUSES = {
    "idle",
    "researching",
    "waiting_go",
    "working",
    "reviewing",
    "blocked",
    "done",
}

VALID_GATE_STATUSES = {
    "locked",
    "pending",
    "waiting_user",
    "approved",
    "skipped",
    "failed",
}

AGENT_CATALOG: list[dict[str, str]] = [
    {"id": "cto", "alias": "@cto", "title": "CTO & Lead Orchestrator", "pole": "business"},
    {"id": "cfo", "alias": "@cfo", "title": "Strategist & CFO", "pole": "business"},
    {"id": "growth", "alias": "@growth", "title": "Growth & Monetization", "pole": "business"},
    {"id": "data", "alias": "@data", "title": "Data Analyst & Scientist", "pole": "business"},
    {"id": "seo", "alias": "@seo", "title": "SEO, GEO & ASO", "pole": "business"},
    {"id": "pm", "alias": "@pm", "title": "Head of Product", "pole": "product"},
    {"id": "ux", "alias": "@ux", "title": "Product Designer", "pole": "product"},
    {"id": "frontend", "alias": "@frontend", "title": "Frontend & Mobile", "pole": "product"},
    {"id": "architect", "alias": "@architect", "title": "System Architect", "pole": "engineering"},
    {"id": "backend", "alias": "@backend", "title": "Backend & Data", "pole": "engineering"},
    {"id": "fintech", "alias": "@fintech", "title": "Fintech & Payments", "pole": "engineering"},
    {"id": "compliance", "alias": "@compliance", "title": "Compliance", "pole": "engineering"},
    {"id": "security", "alias": "@security", "title": "AppSec & Fraud", "pole": "ops"},
    {"id": "qa", "alias": "@qa", "title": "QA & Reliability", "pole": "ops"},
    {"id": "reviewer", "alias": "@reviewer", "title": "Independent Reviewer", "pole": "ops"},
    {"id": "devops", "alias": "@devops", "title": "DevOps / SRE", "pole": "ops"},
]
AGENT_IDS = {a["id"] for a in AGENT_CATALOG}

GATE_CATALOG: list[dict[str, Any]] = [
    {"id": "red_team", "order": 1, "code": "GATE 01", "label": "Red-Team Business"},
    {"id": "mockup", "order": 2, "code": "GATE 02", "label": "Mockup-First UI"},
    {"id": "explicit_go", "order": 3, "code": "GATE 03", "label": "Explicit GO"},
    {"id": "verified_ship", "order": 4, "code": "GATE 04", "label": "Verified Ship"},
]
GATE_IDS = {g["id"] for g in GATE_CATALOG}


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def make_default_agents() -> dict[str, dict[str, Any]]:
    now = utc_now()
    return {
        a["id"]: {
            "id": a["id"],
            "alias": a["alias"],
            "title": a["title"],
            "pole": a["pole"],
            "status": "idle",
            "task": "",
            "summary": "",
            "updated_at": now,
        }
        for a in AGENT_CATALOG
    }


def make_default_gates() -> dict[str, dict[str, Any]]:
    now = utc_now()
    return {
        g["id"]: {
            "id": g["id"],
            "order": g["order"],
            "code": g["code"],
            "label": g["label"],
            "status": "pending" if g["order"] == 1 else "locked",
            "note": "",
            "approved_by": "",
            "updated_at": now,
        }
        for g in GATE_CATALOG
    }


class MissionStore:
    """Atomic JSON persistence for DevilGate missions, agents, gates, handoffs, and proofs."""

    def __init__(self, data_dir: Path) -> None:
        self.data_dir = data_dir
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.state_file = self.data_dir / "state.json"

    def _load(self) -> dict[str, Any]:
        if not self.state_file.exists():
            return {"version": SERVER_VERSION, "active_mission_id": None, "missions": {}}
        try:
            data = json.loads(self.state_file.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or not isinstance(data.get("missions"), dict):
                return {"version": SERVER_VERSION, "active_mission_id": None, "missions": {}}
            return data
        except (OSError, json.JSONDecodeError):
            return {"version": SERVER_VERSION, "active_mission_id": None, "missions": {}}

    def _save(self, data: dict[str, Any]) -> None:
        missions = data.get("missions", {})
        if len(missions) > 30:
            ordered = sorted(
                missions.items(),
                key=lambda kv: kv[1].get("updated_at", ""),
                reverse=True,
            )[:30]
            data["missions"] = dict(ordered)
            if data.get("active_mission_id") not in data["missions"]:
                data["active_mission_id"] = ordered[0][0] if ordered else None

        fd, tmp_path = tempfile.mkstemp(dir=str(self.data_dir), prefix=".state-", suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                json.dump(data, fh, indent=2, ensure_ascii=False)
                fh.write("\n")
            os.replace(tmp_path, self.state_file)
        finally:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)

    def _resolve_mission(self, data: dict[str, Any], mission_id: str | None) -> tuple[str | None, dict[str, Any] | None]:
        missions = data["missions"]
        target_id = mission_id or data.get("active_mission_id")
        if target_id and target_id in missions:
            return target_id, missions[target_id]
        if missions:
            latest_id = max(missions.keys(), key=lambda mid: missions[mid].get("updated_at", ""))
            data["active_mission_id"] = latest_id
            return latest_id, missions[latest_id]
        return None, None

    def snapshot(self, mission_id: str | None = None) -> dict[str, Any]:
        data = self._load()
        resolved_id, mission = self._resolve_mission(data, mission_id)
        mission_summaries = [
            {
                "id": m["id"],
                "title": m["title"],
                "project": m.get("project", ""),
                "status": m.get("status", "active"),
                "updated_at": m.get("updated_at", ""),
            }
            for m in sorted(
                data["missions"].values(),
                key=lambda item: item.get("updated_at", ""),
                reverse=True,
            )
        ]

        if mission is None:
            return {
                "server_version": SERVER_VERSION,
                "active_mission_id": None,
                "missions": mission_summaries,
                "mission": None,
                "default_agents": list(make_default_agents().values()),
                "default_gates": list(make_default_gates().values()),
            }

        ordered_agents = [mission["agents"][a["id"]] for a in AGENT_CATALOG if a["id"] in mission["agents"]]
        ordered_gates = [mission["gates"][g["id"]] for g in GATE_CATALOG if g["id"] in mission["gates"]]
        return {
            "server_version": SERVER_VERSION,
            "active_mission_id": resolved_id,
            "missions": mission_summaries,
            "mission": {
                "id": mission["id"],
                "title": mission["title"],
                "goal": mission["goal"],
                "project": mission.get("project", ""),
                "status": mission.get("status", "active"),
                "created_at": mission["created_at"],
                "updated_at": mission["updated_at"],
                "gates": ordered_gates,
                "agents": ordered_agents,
                "handoffs": mission.get("handoffs", [])[-30:],
                "proofs": mission.get("proofs", [])[-30:],
                "decisions": mission.get("decisions", [])[-30:],
            },
        }

    def start_mission(
        self,
        title: str,
        goal: str,
        project: str = "",
        lead_agent: str = "cto",
        agents: list[str] | None = None,
    ) -> dict[str, Any]:
        if lead_agent not in AGENT_IDS:
            raise ValueError(f"Agent inconnu: {lead_agent}")
        data = self._load()
        now = utc_now()
        mission_id = f"m-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:4]}"
        agent_map = make_default_agents()
        agent_map[lead_agent]["status"] = "researching"
        agent_map[lead_agent]["task"] = f"Orchestration & cadrage: {title}"
        agent_map[lead_agent]["updated_at"] = now

        for aid in agents or []:
            clean_id = aid.lstrip("@").strip().lower()
            if clean_id in agent_map and clean_id != lead_agent:
                agent_map[clean_id]["status"] = "researching"
                agent_map[clean_id]["task"] = f"Assigné à la mission: {title}"
                agent_map[clean_id]["updated_at"] = now

        mission = {
            "id": mission_id,
            "title": title.strip(),
            "goal": goal.strip(),
            "project": project.strip(),
            "status": "active",
            "created_at": now,
            "updated_at": now,
            "gates": make_default_gates(),
            "agents": agent_map,
            "handoffs": [],
            "proofs": [],
            "decisions": [
                {
                    "id": uuid.uuid4().hex[:8],
                    "type": "mission_started",
                    "actor": f"@{lead_agent}",
                    "note": f"Mission lancée : {title.strip()}",
                    "created_at": now,
                }
            ],
        }
        data["missions"][mission_id] = mission
        data["active_mission_id"] = mission_id
        self._save(data)
        return self.snapshot(mission_id)

    def update_agent(
        self,
        agent_id: str,
        status: str,
        task: str = "",
        summary: str = "",
        mission_id: str | None = None,
    ) -> dict[str, Any]:
        clean_id = agent_id.lstrip("@").strip().lower()
        if clean_id.startswith("devilgate-"):
            clean_id = clean_id.removeprefix("devilgate-")
        if clean_id not in AGENT_IDS:
            raise ValueError(f"Agent inconnu: {agent_id}")
        if status not in VALID_AGENT_STATUSES:
            raise ValueError(f"Statut agent invalide: {status}")

        data = self._load()
        resolved_id, mission = self._resolve_mission(data, mission_id)
        if mission is None or resolved_id is None:
            raise ValueError("Aucune mission active. Appelle d'abord devilgate_start_mission.")

        now = utc_now()
        entry = mission["agents"][clean_id]
        entry["status"] = status
        if task:
            entry["task"] = task.strip()
        if summary:
            entry["summary"] = summary.strip()
        entry["updated_at"] = now
        mission["updated_at"] = now
        self._save(data)
        return self.snapshot(resolved_id)

    def update_gate(
        self,
        gate: str,
        status: str,
        note: str = "",
        approved_by: str = "",
        mission_id: str | None = None,
    ) -> dict[str, Any]:
        if gate not in GATE_IDS:
            raise ValueError(f"Porte inconnue: {gate}")
        if status not in VALID_GATE_STATUSES:
            raise ValueError(f"Statut porte invalide: {status}")

        data = self._load()
        resolved_id, mission = self._resolve_mission(data, mission_id)
        if mission is None or resolved_id is None:
            raise ValueError("Aucune mission active. Appelle d'abord devilgate_start_mission.")

        now = utc_now()
        gate_obj = mission["gates"][gate]
        gate_obj["status"] = status
        if note:
            gate_obj["note"] = note.strip()
        if approved_by:
            gate_obj["approved_by"] = approved_by.strip()
        gate_obj["updated_at"] = now

        # Unlock next gate automatically when a gate is approved or skipped
        if status in {"approved", "skipped"}:
            next_order = gate_obj["order"] + 1
            for other in mission["gates"].values():
                if other["order"] == next_order and other["status"] == "locked":
                    other["status"] = "pending"
                    other["updated_at"] = now

        if gate == "verified_ship" and status == "approved":
            mission["status"] = "completed"
        elif status == "failed":
            mission["status"] = "active"

        mission.setdefault("decisions", []).append(
            {
                "id": uuid.uuid4().hex[:8],
                "type": f"gate_{status}",
                "actor": approved_by.strip() or "agent",
                "note": f"{gate_obj['code']} ({gate_obj['label']}) → {status}" + (f" : {note.strip()}" if note.strip() else ""),
                "created_at": now,
            }
        )
        mission["updated_at"] = now
        self._save(data)
        return self.snapshot(resolved_id)

    def record_handoff(
        self,
        from_agent: str,
        to_agent: str,
        title: str,
        facts: list[str] | None = None,
        hypotheses: list[str] | None = None,
        next_actions: list[str] | None = None,
        mission_id: str | None = None,
    ) -> dict[str, Any]:
        src = from_agent.lstrip("@").strip().lower().removeprefix("devilgate-")
        dst = to_agent.lstrip("@").strip().lower().removeprefix("devilgate-")
        if src not in AGENT_IDS or dst not in AGENT_IDS:
            raise ValueError(f"Agent source ou cible inconnu: {from_agent} -> {to_agent}")

        data = self._load()
        resolved_id, mission = self._resolve_mission(data, mission_id)
        if mission is None or resolved_id is None:
            raise ValueError("Aucune mission active. Appelle d'abord devilgate_start_mission.")

        now = utc_now()
        handoff = {
            "id": uuid.uuid4().hex[:8],
            "from_agent": f"@{src}",
            "to_agent": f"@{dst}",
            "title": title.strip(),
            "facts": [str(x).strip() for x in (facts or []) if str(x).strip()],
            "hypotheses": [str(x).strip() for x in (hypotheses or []) if str(x).strip()],
            "next_actions": [str(x).strip() for x in (next_actions or []) if str(x).strip()],
            "created_at": now,
        }
        mission.setdefault("handoffs", []).append(handoff)
        mission["agents"][src]["summary"] = title.strip()
        mission["agents"][src]["updated_at"] = now
        if mission["agents"][dst]["status"] == "idle":
            mission["agents"][dst]["status"] = "researching"
            mission["agents"][dst]["task"] = f"Handoff de @{src}: {title.strip()}"
            mission["agents"][dst]["updated_at"] = now
        mission["updated_at"] = now
        self._save(data)
        return self.snapshot(resolved_id)

    def log_proof(
        self,
        command: str,
        status: str,
        summary: str,
        agent_id: str = "qa",
        mission_id: str | None = None,
    ) -> dict[str, Any]:
        clean_id = agent_id.lstrip("@").strip().lower().removeprefix("devilgate-")
        if clean_id not in AGENT_IDS:
            raise ValueError(f"Agent inconnu: {agent_id}")
        if status not in {"pass", "fail"}:
            raise ValueError("Le statut d'une preuve doit être 'pass' ou 'fail'.")

        data = self._load()
        resolved_id, mission = self._resolve_mission(data, mission_id)
        if mission is None or resolved_id is None:
            raise ValueError("Aucune mission active. Appelle d'abord devilgate_start_mission.")

        now = utc_now()
        proof = {
            "id": uuid.uuid4().hex[:8],
            "agent": f"@{clean_id}",
            "command": command.strip(),
            "status": status,
            "summary": summary.strip(),
            "created_at": now,
        }
        mission.setdefault("proofs", []).append(proof)
        if status == "fail":
            mission["gates"]["verified_ship"]["status"] = "failed"
            mission["gates"]["verified_ship"]["note"] = f"Échec: {command.strip()}"
            mission["gates"]["verified_ship"]["updated_at"] = now
        mission["updated_at"] = now
        self._save(data)
        return self.snapshot(resolved_id)

    def switch_mission(self, mission_id: str) -> dict[str, Any]:
        data = self._load()
        if mission_id not in data["missions"]:
            raise ValueError(f"Mission introuvable: {mission_id}")
        data["active_mission_id"] = mission_id
        self._save(data)
        return self.snapshot(mission_id)


def load_panel_html(panel_html_override: str | None = None) -> str:
    candidates = []
    if panel_html_override:
        candidates.append(Path(panel_html_override))
    env_path = os.environ.get("DEVILGATE_PANEL_HTML")
    if env_path:
        candidates.append(Path(env_path))
    here = Path(__file__).resolve().parent
    candidates.extend(
        [
            here / "control-panel.html",
            here / "ui" / "dist" / "control-panel.html",
        ]
    )
    for path in candidates:
        if path.is_file():
            return path.read_text(encoding="utf-8")
    raise FileNotFoundError("control-panel.html introuvable")


def build_tool_definitions() -> list[dict[str, Any]]:
    pane_meta = {
        "ui": {"resourceUri": APP_URI},
        "com.google.antigravity/ui": {
            "entrypoints": [
                {"type": "aux_pane", "title": "DevilGate", "hideFloatingComposer": True},
                {"type": "global", "title": "DevilGate Control Panel"},
            ]
        },
    }
    inline_meta = {"ui": {"resourceUri": APP_URI}}
    app_only_meta = {"ui": {"visibility": ["app"]}}

    return [
        {
            "name": "devilgate_open_panel",
            "title": "DevilGate Control Panel",
            "description": "Ouvre ou rafraîchit le DevilGate Control Panel (mission active, 4 Portes d'Airain, statut des 16 agents, handoffs et preuves).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "mission_id": {"type": "string", "description": "ID optionnel d'une mission spécifique."},
                },
            },
            "_meta": pane_meta,
        },
        {
            "name": "devilgate_start_mission",
            "title": "Démarrer une mission DevilGate",
            "description": "Crée une nouvelle mission DevilGate persistante, initialise les 4 Portes d'Airain et active les agents assignés.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Titre court de la mission."},
                    "goal": {"type": "string", "description": "Objectif concret et critère de succès."},
                    "project": {"type": "string", "description": "Nom du projet cible (ex. Couturart, Ligeo)."},
                    "lead_agent": {"type": "string", "description": "Agent pilote (défaut: cto)."},
                    "agents": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Liste des agents mobilisés au démarrage (ex. ['data', 'ux']).",
                    },
                },
                "required": ["title", "goal"],
            },
            "_meta": inline_meta,
        },
        {
            "name": "devilgate_update_agent",
            "title": "Mettre à jour un agent DevilGate",
            "description": "Met à jour le statut temps réel d'un des 16 agents (idle, researching, waiting_go, working, reviewing, blocked, done) dans le Control Panel.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "agent_id": {"type": "string", "description": "ID de l'agent (ex. data, cto, ux, backend, qa)."},
                    "status": {
                        "type": "string",
                        "enum": sorted(VALID_AGENT_STATUSES),
                        "description": "Nouveau statut de l'agent.",
                    },
                    "task": {"type": "string", "description": "Tâche en cours."},
                    "summary": {"type": "string", "description": "Dernier résultat ou point de blocage."},
                    "mission_id": {"type": "string", "description": "ID de mission optionnel."},
                },
                "required": ["agent_id", "status"],
            },
        },
        {
            "name": "devilgate_update_gate",
            "title": "Mettre à jour une Porte d'Airain",
            "description": "Met à jour le statut d'une des 4 Portes d'Airain (red_team, mockup, explicit_go, verified_ship).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "gate": {"type": "string", "enum": ["red_team", "mockup", "explicit_go", "verified_ship"]},
                    "status": {"type": "string", "enum": sorted(VALID_GATE_STATUSES)},
                    "note": {"type": "string", "description": "Justification ou synthèse de la validation."},
                    "approved_by": {"type": "string", "description": "Qui a validé (ex. user, @cfo, @qa)."},
                    "mission_id": {"type": "string"},
                },
                "required": ["gate", "status"],
            },
        },
        {
            "name": "devilgate_record_handoff",
            "title": "Enregistrer un handoff structuré",
            "description": "Enregistre un passage de relais structuré entre deux agents DevilGate (faits vérifiés, hypothèses, actions suivantes).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "from_agent": {"type": "string"},
                    "to_agent": {"type": "string"},
                    "title": {"type": "string"},
                    "facts": {"type": "array", "items": {"type": "string"}},
                    "hypotheses": {"type": "array", "items": {"type": "string"}},
                    "next_actions": {"type": "array", "items": {"type": "string"}},
                    "mission_id": {"type": "string"},
                },
                "required": ["from_agent", "to_agent", "title"],
            },
        },
        {
            "name": "devilgate_log_proof",
            "title": "Journaliser une preuve de vérification",
            "description": "Enregistre le résultat réel d'une commande de vérification (tests, typecheck, build, audit) pour la Porte 04.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "command": {"type": "string"},
                    "status": {"type": "string", "enum": ["pass", "fail"]},
                    "summary": {"type": "string"},
                    "agent_id": {"type": "string"},
                    "mission_id": {"type": "string"},
                },
                "required": ["command", "status", "summary"],
            },
        },
        {
            "name": "devilgate_get_state",
            "title": "Lire l'état DevilGate",
            "description": "Lit l'état persistant de la mission active (portes, 16 agents, handoffs, preuves et décisions).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "mission_id": {"type": "string"},
                },
            },
            "_meta": {"ui": {"visibility": ["model", "app"]}},
        },
        {
            "name": "devilgate_app_set_gate",
            "title": "Mettre à jour une porte depuis le Control Panel",
            "description": "Outil réservé au Control Panel pour persister immédiatement un GO ou une demande d'ajustement.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "gate": {"type": "string", "enum": ["red_team", "mockup", "explicit_go", "verified_ship"]},
                    "status": {"type": "string", "enum": sorted(VALID_GATE_STATUSES)},
                    "note": {"type": "string"},
                    "mission_id": {"type": "string"},
                },
                "required": ["gate", "status"],
            },
            "_meta": app_only_meta,
        },
        {
            "name": "devilgate_app_switch_mission",
            "title": "Changer de mission active depuis le Control Panel",
            "description": "Outil réservé au Control Panel pour basculer entre les missions enregistrées.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "mission_id": {"type": "string"},
                },
                "required": ["mission_id"],
            },
            "_meta": app_only_meta,
        },
    ]


def summarize_snapshot(snap: dict[str, Any], prefix: str = "") -> str:
    mission = snap.get("mission")
    if not mission:
        return (prefix + " " if prefix else "") + "Aucune mission active dans DevilGate (16 agents prêts)."
    active_agents = [f"{a['alias']}({a['status']})" for a in mission["agents"] if a["status"] != "idle"]
    gates = ", ".join(f"{g['code']}:{g['status']}" for g in mission["gates"])
    parts = [
        f"{prefix} " if prefix else "",
        f"Mission [{mission['id']}] « {mission['title']} » ({mission['status']})",
        f"| Portes: {gates}",
        f"| Agents actifs: {', '.join(active_agents) if active_agents else 'aucun'}",
        f"| Handoffs: {len(mission['handoffs'])}, Preuves: {len(mission['proofs'])}",
    ]
    return " ".join(p for p in parts if p).strip()


class DevilGateMCPServer:
    def __init__(self, store: MissionStore, panel_html_override: str | None = None) -> None:
        self.store = store
        self.panel_html_override = panel_html_override
        self.tools = build_tool_definitions()

    def handle_message(self, msg: dict[str, Any]) -> dict[str, Any] | None:
        method = msg.get("method")
        msg_id = msg.get("id")
        params = msg.get("params") or {}

        # Notifications have no id and expect no reply
        if msg_id is None:
            return None

        try:
            if method == "initialize":
                proto = params.get("protocolVersion") or "2025-06-18"
                return self._ok(
                    msg_id,
                    {
                        "protocolVersion": proto,
                        "capabilities": {
                            "tools": {"listChanged": False},
                            "resources": {"listChanged": False},
                        },
                        "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                    },
                )
            if method == "ping":
                return self._ok(msg_id, {})
            if method == "tools/list":
                return self._ok(msg_id, {"tools": self.tools})
            if method == "tools/call":
                return self._ok(msg_id, self._call_tool(params.get("name", ""), params.get("arguments") or {}))
            if method == "resources/list":
                return self._ok(
                    msg_id,
                    {
                        "resources": [
                            {
                                "uri": APP_URI,
                                "name": "DevilGate Control Panel",
                                "description": "Tableau de bord interactif DevilGate : mission active, 4 Portes d'Airain, 16 agents, handoffs et preuves.",
                                "mimeType": APP_MIME,
                                "_meta": {
                                    "ui": {"prefersBorder": False},
                                    "com.google.antigravity/ui": {"scrollable": True},
                                },
                            }
                        ]
                    },
                )
            if method == "resources/templates/list":
                return self._ok(msg_id, {"resourceTemplates": []})
            if method == "resources/read":
                uri = params.get("uri")
                if uri != APP_URI:
                    return self._err(msg_id, -32602, f"Ressource inconnue: {uri}")
                html = load_panel_html(self.panel_html_override)
                return self._ok(
                    msg_id,
                    {
                        "contents": [
                            {
                                "uri": APP_URI,
                                "mimeType": APP_MIME,
                                "text": html,
                                "_meta": {
                                    "ui": {"prefersBorder": False},
                                    "com.google.antigravity/ui": {"scrollable": True},
                                },
                            }
                        ]
                    },
                )
            return self._err(msg_id, -32601, f"Méthode non supportée: {method}")
        except Exception as exc:  # noqa: BLE001
            return self._err(msg_id, -32603, str(exc))

    def _call_tool(self, name: str, args: dict[str, Any]) -> dict[str, Any]:
        try:
            if name in {"devilgate_open_panel", "devilgate_get_state"}:
                snap = self.store.snapshot(args.get("mission_id"))
                return {
                    "content": [{"type": "text", "text": summarize_snapshot(snap)}],
                    "structuredContent": snap,
                    "isError": False,
                }
            if name == "devilgate_start_mission":
                snap = self.store.start_mission(
                    title=str(args["title"]),
                    goal=str(args["goal"]),
                    project=str(args.get("project", "")),
                    lead_agent=str(args.get("lead_agent", "cto")),
                    agents=args.get("agents"),
                )
                return {
                    "content": [{"type": "text", "text": summarize_snapshot(snap, "Mission démarrée.")}],
                    "structuredContent": snap,
                    "isError": False,
                }
            if name == "devilgate_update_agent":
                snap = self.store.update_agent(
                    agent_id=str(args["agent_id"]),
                    status=str(args["status"]),
                    task=str(args.get("task", "")),
                    summary=str(args.get("summary", "")),
                    mission_id=args.get("mission_id"),
                )
                return {
                    "content": [{"type": "text", "text": summarize_snapshot(snap, f"Agent @{args['agent_id']} mis à jour.")}],
                    "structuredContent": snap,
                    "isError": False,
                }
            if name in {"devilgate_update_gate", "devilgate_app_set_gate"}:
                approved_by = "user (Control Panel)" if name == "devilgate_app_set_gate" else str(args.get("approved_by", ""))
                snap = self.store.update_gate(
                    gate=str(args["gate"]),
                    status=str(args["status"]),
                    note=str(args.get("note", "")),
                    approved_by=approved_by,
                    mission_id=args.get("mission_id"),
                )
                return {
                    "content": [{"type": "text", "text": summarize_snapshot(snap, f"Porte {args['gate']} → {args['status']}.")}],
                    "structuredContent": snap,
                    "isError": False,
                }
            if name == "devilgate_record_handoff":
                snap = self.store.record_handoff(
                    from_agent=str(args["from_agent"]),
                    to_agent=str(args["to_agent"]),
                    title=str(args["title"]),
                    facts=args.get("facts"),
                    hypotheses=args.get("hypotheses"),
                    next_actions=args.get("next_actions"),
                    mission_id=args.get("mission_id"),
                )
                return {
                    "content": [{"type": "text", "text": summarize_snapshot(snap, "Handoff enregistré.")}],
                    "structuredContent": snap,
                    "isError": False,
                }
            if name == "devilgate_log_proof":
                snap = self.store.log_proof(
                    command=str(args["command"]),
                    status=str(args["status"]),
                    summary=str(args["summary"]),
                    agent_id=str(args.get("agent_id", "qa")),
                    mission_id=args.get("mission_id"),
                )
                return {
                    "content": [{"type": "text", "text": summarize_snapshot(snap, f"Preuve ({args['status']}) enregistrée.")}],
                    "structuredContent": snap,
                    "isError": False,
                }
            if name == "devilgate_app_switch_mission":
                snap = self.store.switch_mission(str(args["mission_id"]))
                return {
                    "content": [{"type": "text", "text": summarize_snapshot(snap, "Mission active changée.")}],
                    "structuredContent": snap,
                    "isError": False,
                }
            return {
                "content": [{"type": "text", "text": f"Outil inconnu: {name}"}],
                "isError": True,
            }
        except (KeyError, ValueError) as exc:
            return {
                "content": [{"type": "text", "text": f"Erreur DevilGate MCP: {exc}"}],
                "isError": True,
            }

    @staticmethod
    def _ok(msg_id: Any, result: dict[str, Any]) -> dict[str, Any]:
        return {"jsonrpc": "2.0", "id": msg_id, "result": result}

    @staticmethod
    def _err(msg_id: Any, code: int, message: str) -> dict[str, Any]:
        return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": code, "message": message}}


def run_stdio(server: DevilGateMCPServer) -> None:
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError as exc:
            err = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(exc)}}
            sys.stdout.write(json.dumps(err, ensure_ascii=False) + "\n")
            sys.stdout.flush()
            continue

        response = server.handle_message(msg)
        if response is not None:
            sys.stdout.write(json.dumps(response, ensure_ascii=False) + "\n")
            sys.stdout.flush()


def main() -> None:
    parser = argparse.ArgumentParser(description="DevilGate MCP stdio server")
    parser.add_argument("--data-dir", default=os.environ.get("DEVILGATE_DATA_DIR", str(Path.home() / ".devilgate")))
    parser.add_argument("--panel-html", default=None)
    args = parser.parse_args()

    store = MissionStore(Path(args.data_dir))
    server = DevilGateMCPServer(store, panel_html_override=args.panel_html)
    run_stdio(server)


if __name__ == "__main__":
    main()
