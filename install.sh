#!/usr/bin/env bash
set -euo pipefail

# DevilGate Installer — installe ou met à jour l'équipe d'agents IA dans un projet cible.
# Usage :
#   ./install.sh [DOSSIER_CIBLE] [--force] [--no-agents-md] [--repo URL] [--branch BRANCH]
#
# Exemples :
#   ./install.sh /chemin/vers/mon-projet
#   ./install.sh . --force
#   curl -fsSL https://raw.githubusercontent.com/sokevinjonas/DevilGate/main/install.sh | bash -s -- /chemin/vers/mon-projet

DEFAULT_REPO_HTTPS="${DEVILGATE_REPO:-https://github.com/sokevinjonas/DevilGate.git}"
DEFAULT_REPO_SSH="git@github.com:sokevinjonas/DevilGate.git"
BRANCH="${DEVILGATE_BRANCH:-main}"
TARGET_DIR=""
FORCE=0
UPDATE_AGENTS_MD=1
CUSTOM_REPO=""

usage() {
  cat <<'EOF'
Usage: install.sh [DOSSIER_CIBLE] [OPTIONS]

Installe DevilGate (agent-team/, .agents/ et section AGENTS.md) dans un projet.

Arguments:
  DOSSIER_CIBLE       Dossier du projet cible (par défaut : dossier courant ".")

Options:
  -f, --force         Remplace agent-team/ existant pour mettre à jour DevilGate
  --no-agents-md      Ne crée pas et ne modifie pas AGENTS.md
  --repo URL          URL Git source personnalisée
  --branch BRANCH     Branche Git à utiliser (défaut : main)
  -h, --help          Affiche cette aide
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    -f|--force)
      FORCE=1
      shift
      ;;
    --no-agents-md)
      UPDATE_AGENTS_MD=0
      shift
      ;;
    --repo)
      [[ $# -ge 2 ]] || { echo "Erreur : --repo attend une URL" >&2; exit 1; }
      CUSTOM_REPO="$2"
      shift 2
      ;;
    --branch)
      [[ $# -ge 2 ]] || { echo "Erreur : --branch attend un nom de branche" >&2; exit 1; }
      BRANCH="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    -*)
      echo "Option inconnue : $1" >&2
      usage >&2
      exit 1
      ;;
    *)
      if [[ -z "$TARGET_DIR" ]]; then
        TARGET_DIR="$1"
      else
        echo "Argument inattendu : $1" >&2
        usage >&2
        exit 1
      fi
      shift
      ;;
  esac
done

TARGET_DIR="${TARGET_DIR:-.}"
mkdir -p "$TARGET_DIR"
TARGET_REAL="$(cd "$TARGET_DIR" && pwd -P)"

TMP_DIR=""
cleanup() {
  if [[ -n "$TMP_DIR" && -d "$TMP_DIR" ]]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT

# Détermine la source : clone local si exécuté depuis le dépôt DevilGate, sinon clone temporaire GitHub.
SCRIPT_DIR=""
if [[ -n "${BASH_SOURCE[0]:-}" && -f "${BASH_SOURCE[0]}" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
fi

if [[ -z "$CUSTOM_REPO" && -n "$SCRIPT_DIR" && -d "$SCRIPT_DIR/agent-team" && -f "$SCRIPT_DIR/AGENTS.template.md" ]]; then
  SRC_DIR="$SCRIPT_DIR"
else
  command -v git >/dev/null 2>&1 || { echo "Erreur : git est requis pour télécharger DevilGate." >&2; exit 1; }
  TMP_DIR="$(mktemp -d)"
  REPO_URL="${CUSTOM_REPO:-$DEFAULT_REPO_HTTPS}"
  echo "Téléchargement de DevilGate ($BRANCH)..."
  if ! git clone --depth 1 --branch "$BRANCH" "$REPO_URL" "$TMP_DIR/DevilGate" 2>/dev/null; then
    if [[ -z "$CUSTOM_REPO" ]]; then
      echo "Tentative via SSH ($DEFAULT_REPO_SSH)..."
      git clone --depth 1 --branch "$BRANCH" "$DEFAULT_REPO_SSH" "$TMP_DIR/DevilGate"
    else
      echo "Erreur : impossible de cloner $REPO_URL (branche $BRANCH)." >&2
      exit 1
    fi
  fi
  SRC_DIR="$TMP_DIR/DevilGate"
fi

SRC_REAL="$(cd "$SRC_DIR" && pwd -P)"
if [[ "$SRC_REAL" == "$TARGET_REAL" ]]; then
  echo "Erreur : le dossier cible est déjà le dépôt source DevilGate ($TARGET_REAL)." >&2
  exit 1
fi

if [[ -e "$TARGET_REAL/agent-team" ]]; then
  if [[ "$FORCE" -ne 1 ]]; then
    echo "Erreur : $TARGET_REAL/agent-team existe déjà." >&2
    echo "Relance avec --force pour mettre à jour DevilGate." >&2
    exit 1
  fi
  rm -rf "$TARGET_REAL/agent-team"
fi

echo "Installation de DevilGate dans : $TARGET_REAL"
cp -a "$SRC_REAL/agent-team" "$TARGET_REAL/agent-team"

# Prépare .agents/skills.json et le lien symbolique relatif .agents/skills -> ../agent-team/skills
mkdir -p "$TARGET_REAL/.agents"
if [[ -L "$TARGET_REAL/.agents/skills" || -e "$TARGET_REAL/.agents/skills" ]]; then
  rm -rf "$TARGET_REAL/.agents/skills"
fi
ln -s "../agent-team/skills" "$TARGET_REAL/.agents/skills"

if [[ ! -f "$TARGET_REAL/.agents/skills.json" ]]; then
  cp "$SRC_REAL/.agents/skills.json" "$TARGET_REAL/.agents/skills.json"
elif command -v python3 >/dev/null 2>&1; then
  python3 - "$TARGET_REAL/.agents/skills.json" <<'PY'
import json
import sys
from pathlib import Path

path = Path(sys.argv[1])
data = json.loads(path.read_text(encoding="utf-8"))
entries = data.setdefault("entries", [])
if not any(isinstance(e, dict) and e.get("path") == "agent-team/skills" for e in entries):
    entries.append({"path": "agent-team/skills"})
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
PY
fi

# Crée ou met à jour AGENTS.md de manière idempotente
if [[ "$UPDATE_AGENTS_MD" -eq 1 && -f "$SRC_REAL/AGENTS.template.md" ]]; then
  AGENTS_FILE="$TARGET_REAL/AGENTS.md"
  if [[ ! -f "$AGENTS_FILE" ]]; then
    cp "$SRC_REAL/AGENTS.template.md" "$AGENTS_FILE"
    echo "Créé : $AGENTS_FILE"
  elif command -v python3 >/dev/null 2>&1; then
    python3 - "$AGENTS_FILE" "$SRC_REAL/AGENTS.template.md" <<'PY'
import re
import sys
from pathlib import Path

agents_path = Path(sys.argv[1])
tpl = Path(sys.argv[2]).read_text(encoding="utf-8").strip()
content = agents_path.read_text(encoding="utf-8")
pattern = re.compile(r"<!-- DEVILGATE:START -->.*?<!-- DEVILGATE:END -->", re.S)

if pattern.search(content):
    updated = pattern.sub(tpl, content, count=1)
    action = "Mis à jour"
else:
    sep = "\n\n" if content.strip() else ""
    updated = content.rstrip() + sep + tpl + "\n"
    action = "Complété"

agents_path.write_text(updated, encoding="utf-8")
print(f"{action} : {agents_path}")
PY
  else
    if ! grep -q "DEVILGATE:START" "$AGENTS_FILE"; then
      printf '\n\n' >> "$AGENTS_FILE"
      cat "$SRC_REAL/AGENTS.template.md" >> "$AGENTS_FILE"
      echo "Complété : $AGENTS_FILE"
    fi
  fi
fi

# Validation automatique du catalogue si Python 3 + PyYAML sont disponibles
if command -v python3 >/dev/null 2>&1 && python3 -c "import yaml" 2>/dev/null; then
  (cd "$TARGET_REAL" && python3 agent-team/check.py)
else
  echo "Note : installe python3 + pyyaml pour lancer 'python3 agent-team/check.py'."
fi

echo "DevilGate est prêt dans $TARGET_REAL !"
