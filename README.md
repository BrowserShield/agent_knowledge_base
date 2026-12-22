# agent_knowledge_base — BrowserShield findings knowledge base

A **findings** knowledge base (graph KB) for BrowserShield development,
derived from `Project Report Final.pdf` — *BrowserShield: A Distributed
Browser Fingerprinting and Fraud Detection Framework*, CSD415 Project
Phase I (design report), October 2026, Model Engineering College (MEC),
Thrikkakara, Kochi — APJ Abdul Kalam Technological University.

Authors: Adithyan A S (MDL23CS015), Akshay B (MDL23CS025),
Evaan Antony Philip (MDL23CS071), Hari Govind N (MDL23CS081).
Guide: Kiran Mary Matthew. Coordinator/HoD: Dr. Sindhu L.

This KB answers **why / what / where / when** from the report and maps every
finding to the frontend and backend work it supports. It contains **no code
mirror** — the previous verbatim mirror of `fingerprint-engine-source` was
removed by design; findings cite report sections, tables, and figures.

## Contents

| Path | What |
|---|---|
| `knowledge_base/index.md` | Findings index — start here |
| `knowledge_base/metadata.json` | Source identity + totals (generated) |
| `knowledge_base/docs/01..10` | Findings docs: why (01–02), what (03–05), where (06), when (07), FE map (08), BE map (09), open TBDs (10) |
| `knowledge_base/docs/11-implementation-decisions.md` | Post-Phase I decisions recorded through OpenSpec changes (not report findings) |
| `knowledge_graph/nodes.json` | Structured graph source (authored) |
| `knowledge_graph/graph.json` / `graph.md` | Generated concept graph (177 nodes, 163 edges) |
| `knowledge_graph/README.md` | Graph schema |
| `skill/browser-kg/` | OpenCode skill that queries this KB (installs it if missing) |
| `scripts/build_graph.py` | Validates `nodes.json`, regenerates graph + metadata |
| `scripts/install.sh` | Installs KB to `~/.browser-kg/kg` + skill to OpenCode global skills |

## Install (team members, OpenCode harness)

```bash
bash scripts/install.sh
# KB      -> ~/.browser-kg/kg
# skill   -> ~/.config/opencode/skills/browser-kg
```

If the KB is missing when the `browser-kg` skill is invoked, the skill runs
this installer first (clone fallback:
`https://github.com/BrowserShield/agent_knowledge_base.git`).

## Query

```bash
python3 ~/.config/opencode/skills/browser-kg/scripts/query_kb.py similarity risk
python3 ~/.config/opencode/skills/browser-kg/scripts/query_kb.py --node mod:compute-engine
python3 ~/.config/opencode/skills/browser-kg/scripts/query_kb.py --neighbors rule:low-similarity
```

## Rebuild

```bash
python3 scripts/build_graph.py   # nodes.json -> graph.json/graph.md + metadata.json
```

Edit findings in `knowledge_base/docs/*.md` and graph source in
`knowledge_graph/nodes.json` (never edit generated `graph.json` directly),
then rebuild. Closed TBDs also land as OpenSpec changes in
`browser-agent-specs` first.

## License

Apache-2.0 (see `LICENSE`). Findings summarize the team's own Phase I
report; the report itself lives in the `documentation` repo.
