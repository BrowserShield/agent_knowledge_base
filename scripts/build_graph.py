#!/usr/bin/env python3
"""Validate knowledge_graph/nodes.json and build graph.json, graph.md, KB metadata.

Findings KB pipeline: docs/*.md (authored findings) + nodes.json (structured
graph) -> graph.json/graph.md (queryable graph) + knowledge_base/metadata.json.
Stdlib only. Run from anywhere: python3 scripts/build_graph.py [--root DIR]
"""
import argparse
import collections
import json
import pathlib
import sys

SOURCE = {
    "report": "Project Report Final.pdf",
    "report_repo": "documentation",
    "title": "BrowserShield: A Distributed Browser Fingerprinting and Fraud Detection Framework",
    "phase": "CSD415 Project Phase I (design report), October 2026",
    "institution": "Model Engineering College, Thrikkakara, Kochi 682021, APJ Abdul Kalam Technological University",
    "authors": [
        "MDL23CS015 Adithyan A S",
        "MDL23CS025 Akshay B",
        "MDL23CS071 Evaan Antony Philip",
        "MDL23CS081 Hari Govind N",
    ],
    "guide": "Kiran Mary Matthew, Assistant Professor",
    "coordinator": "Dr. Sindhu L",
    "generated_from": "knowledge_graph/nodes.json",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    script_dir = pathlib.Path(__file__).resolve().parent
    ap.add_argument("--root", default=str(script_dir.parent),
                    help="KB repo root (default: parent of scripts/)")
    args = ap.parse_args()
    root = pathlib.Path(args.root)
    nodes_path = root / "knowledge_graph" / "nodes.json"
    data = json.loads(nodes_path.read_text(encoding="utf-8"))
    nodes, edges = data["nodes"], data["edges"]

    errors = []
    ids = [n["id"] for n in nodes]
    dupes = [i for i, c in collections.Counter(ids).items() if c > 1]
    if dupes:
        errors.append(f"duplicate node ids: {dupes}")
    idset = set(ids)
    docs_dir = root / "knowledge_base" / "docs"
    doc_files = {p.name for p in docs_dir.glob("*.md")}
    for n in nodes:
        for field in ("id", "kind", "title", "doc", "ref", "summary"):
            if not n.get(field):
                errors.append(f"node {n.get('id', '?')}: missing/empty {field}")
        if n.get("doc") and n["doc"] not in doc_files and n["doc"] != "index.md":
            errors.append(f"node {n['id']}: doc not found: {n['doc']}")
    for e in edges:
        for side in ("from", "to"):
            if e.get(side) not in idset:
                errors.append(f"edge {e.get('from')}->{e.get('to')}: unknown {side} node")
        if not e.get("kind"):
            errors.append(f"edge {e.get('from')}->{e.get('to')}: missing kind")
    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    kind_counts = collections.Counter(n["kind"] for n in nodes)
    edge_counts = collections.Counter(e["kind"] for e in edges)
    graph = {
        "source": SOURCE,
        "counts": {"nodes": len(nodes), "edges": len(edges),
                   "kinds": dict(sorted(kind_counts.items())),
                   "edge_kinds": dict(sorted(edge_counts.items()))},
        "nodes": nodes,
        "edges": edges,
    }
    (root / "knowledge_graph" / "graph.json").write_text(
        json.dumps(graph, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    lines = ["# Knowledge graph — BrowserShield findings", "",
             f"Source: *{SOURCE['title']}* ({SOURCE['phase']}). "
             f"Report file `Project Report Final.pdf` in BrowserShield/documentation. "
             f"{len(nodes)} nodes, {len(edges)} edges. Rebuild: `python3 scripts/build_graph.py`.", ""]
    by_kind = collections.defaultdict(list)
    for n in nodes:
        by_kind[n["kind"]].append(n)
    for kind in sorted(by_kind):
        lines += [f"## {kind} ({len(by_kind[kind])})", "",
                  "| id | title | report ref | doc |", "|---|---|---|---|"]
        for n in sorted(by_kind[kind], key=lambda x: x["id"]):
            lines.append(f"| `{n['id']}` | {n['title']} | {n['ref']} | {n['doc']} |")
        lines.append("")
    lines += ["## Edges", "", "| from | relation | to |", "|---|---|---|"]
    for e in edges:
        lines.append(f"| `{e['from']}` | {e['kind']} | `{e['to']}` |")
    lines.append("")
    (root / "knowledge_graph" / "graph.md").write_text("\n".join(lines), encoding="utf-8")

    metadata = {
        "source": SOURCE,
        "totals": {"docs": len(doc_files), "nodes": len(nodes), "edges": len(edges)},
        "kinds": dict(sorted(kind_counts.items())),
        "edge_kinds": dict(sorted(edge_counts.items())),
    }
    (root / "knowledge_base" / "metadata.json").write_text(
        json.dumps(metadata, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"graph.json: {len(nodes)} nodes, {len(edges)} edges; "
          f"docs: {len(doc_files)}; kinds: {len(kind_counts)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
