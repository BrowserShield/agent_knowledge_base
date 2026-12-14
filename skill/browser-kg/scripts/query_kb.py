#!/usr/bin/env python3
"""Query the BrowserShield findings KB (docs + concept graph).

Usage:
  query_kb.py <terms...>            ranked search over findings docs
  query_kb.py --node <id>           print one graph node
  query_kb.py --neighbors <id>      print edges touching a node

KB root resolution: $BROWSER_KG_HOME, else ~/.browser-kg/kg,
else the agent_knowledge_base repo containing this script.
Exits 2 with an install hint if no KB is found.
"""

import json
import os
import sys
from pathlib import Path


def find_root() -> Path | None:
    candidates = []
    if os.environ.get("BROWSER_KG_HOME"):
        candidates.append(Path(os.environ["BROWSER_KG_HOME"]).expanduser())
    candidates.append(Path.home() / ".browser-kg" / "kg")
    # Installed skill: ~/.config/opencode/skills/browser-kg/scripts/...
    # Repo checkout:  agent_knowledge_base/skill/browser-kg/scripts/...
    here = Path(__file__).resolve()
    for parent in here.parents:
        candidates.append(parent)
    for cand in candidates:
        if (cand / "knowledge_graph" / "graph.json").is_file():
            return cand
    return None


def load_graph(root: Path) -> dict:
    return json.loads((root / "knowledge_graph" / "graph.json").read_text())


def cmd_node(root: Path, node_id: str) -> int:
    graph = load_graph(root)
    nodes = {n["id"]: n for n in graph["nodes"]}
    node = nodes.get(node_id)
    if node is None:
        print(f"node not found: {node_id}")
        print("hint: ids look like req:FR3, mod:compute-engine, tbd:5-similarity-function")
        return 1
    print(json.dumps(node, indent=2, ensure_ascii=False))
    return 0


def cmd_neighbors(root: Path, node_id: str) -> int:
    graph = load_graph(root)
    nodes = {n["id"]: n for n in graph["nodes"]}
    if node_id not in nodes:
        print(f"node not found: {node_id}")
        return 1
    print(f"{node_id} — {nodes[node_id]['title']} [{nodes[node_id]['kind']}]")
    for e in graph["edges"]:
        if e["from"] == node_id:
            tgt = nodes.get(e["to"], {})
            print(f"  -{e['kind']}-> {e['to']} {tgt.get('title', '')}".rstrip())
        elif e["to"] == node_id:
            src = nodes.get(e["from"], {})
            print(f"  <-{e['kind']}- {e['from']} {src.get('title', '')}".rstrip())
    return 0


def cmd_search(root: Path, terms: list[str]) -> int:
    docs_dir = root / "knowledge_base" / "docs"
    files = [root / "knowledge_base" / "index.md"] + sorted(docs_dir.glob("*.md"))
    lowered = [t.lower() for term in terms for t in term.split()]
    hits = []
    for path in files:
        if not path.is_file():
            continue
        lines = path.read_text(errors="ignore").splitlines()
        score = 0
        excerpts = []
        for i, line in enumerate(lines, 1):
            low = line.lower()
            matched = sum(low.count(t) for t in lowered)
            if matched:
                score += matched
                if len(excerpts) < 5:
                    excerpts.append((i, line.strip()[:160]))
        if score:
            hits.append((score, path, excerpts))
    hits.sort(key=lambda h: -h[0])
    for score, path, excerpts in hits:
        rel = path.relative_to(root)
        print(f"\n{rel} ({score} matches)")
        for lineno, text in excerpts:
            print(f"  {rel}:{lineno}: {text}")
    if not hits:
        print("no matches in findings docs; try --node / --neighbors," )
        print("or broader terms (see knowledge_base/index.md)")
        return 1
    return 0


def main(argv: list[str]) -> int:
    root = find_root()
    if root is None:
        print("BrowserShield findings KB not installed.", file=sys.stderr)
        print("Install it (copies agent_knowledge_base to ~/.browser-kg/kg):", file=sys.stderr)
        print("  bash ~/.config/opencode/skills/browser-kg/scripts/install.sh", file=sys.stderr)
        print("  # or from a clone: bash scripts/install.sh", file=sys.stderr)
        return 2
    if len(argv) >= 2 and argv[0] == "--node":
        return cmd_node(root, argv[1])
    if len(argv) >= 2 and argv[0] == "--neighbors":
        return cmd_neighbors(root, argv[1])
    if not argv:
        print(__doc__)
        return 2
    return cmd_search(root, argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
