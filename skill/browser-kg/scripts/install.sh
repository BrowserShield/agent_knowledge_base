#!/usr/bin/env bash
# Install the BrowserShield findings knowledge base + this skill.
#
#   KB:    <repo> (or a fresh clone of REPO_URL) -> ${BROWSER_KG_HOME:-~/.browser-kg/kg}
#   Skill: this skill dir -> ${OPENCODE_SKILLS_DIR:-~/.config/opencode/skills}/browser-kg
#
# Idempotent: re-running updates the installed copy in place.
set -euo pipefail

KB_HOME="${BROWSER_KG_HOME:-$HOME/.browser-kg/kg}"
REPO_URL="${BROWSER_KG_REPO:-https://github.com/BrowserShield/agent_knowledge_base.git}"
OC_SKILLS="${OPENCODE_SKILLS_DIR:-$HOME/.config/opencode/skills}"

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPO_ROOT="$(cd "$SKILL_DIR/../.." && pwd)"

copy_tree() { # src dst — mirrors src into dst (stale files removed)
  mkdir -p "$2"
  if command -v rsync >/dev/null 2>&1; then
    rsync -a --delete --exclude=.git --exclude=.DS_Store "$1/" "$2/"
  else
    rm -rf "$2"
    mkdir -p "$2"
    cp -R "$1/." "$2/"
  fi
}

if [ -f "$REPO_ROOT/knowledge_graph/graph.json" ]; then
  if [ "$REPO_ROOT" != "$KB_HOME" ]; then
    echo "Installing knowledge base: $REPO_ROOT -> $KB_HOME"
    copy_tree "$REPO_ROOT" "$KB_HOME"
  else
    echo "Knowledge base already at $KB_HOME"
  fi
else
  if [ -e "$KB_HOME/knowledge_graph/graph.json" ]; then
    echo "Updating knowledge base in $KB_HOME"
    git -C "$KB_HOME" pull --ff-only || true
  else
    echo "Cloning knowledge base: $REPO_URL -> $KB_HOME"
    rm -rf "$KB_HOME"
    git clone --depth 1 "$REPO_URL" "$KB_HOME"
  fi
fi

SKILL_DEST="$OC_SKILLS/browser-kg"
if [ "$SKILL_DIR" != "$SKILL_DEST" ]; then
  echo "Installing OpenCode skill: $SKILL_DIR -> $SKILL_DEST"
  copy_tree "$SKILL_DIR" "$SKILL_DEST"
else
  echo "Skill already installed at $SKILL_DEST"
fi

python3 - "$KB_HOME" <<'PY'
import json, pathlib, sys
kb = pathlib.Path(sys.argv[1])
meta_path = kb / "knowledge_base" / "metadata.json"
if meta_path.is_file():
    m = json.loads(meta_path.read_text())
    s, t = m["source"], m["totals"]
    print(f"KB ready: {s.get('phase', 'findings KB')} | {t['docs']} docs | "
          f"{t['nodes']} nodes | {t['edges']} edges")
else:
    print(f"KB installed at {kb} (no metadata.json found)")
PY
echo "Done. Query with: python3 \"$SKILL_DEST/scripts/query_kb.py\" <terms>"
