# Pipeline — how this KB is built and refreshed

```text
Project Report Final.pdf (BrowserShield/documentation, Phase I, Oct 2026)
        │  human authoring (findings, cited §/Table/Fig)
        ▼
knowledge_base/docs/01..10 + knowledge_graph/nodes.json   (authored sources)
        │  python3 scripts/build_graph.py
        ▼
knowledge_graph/graph.json + graph.md                     (generated)
knowledge_base/metadata.json                              (generated totals)
        │  bash scripts/install.sh
        ▼
~/.browser-kg/kg  +  skill -> ~/.config/opencode/skills/browser-kg
        ▲
browser-kg skill (OpenCode): install-if-missing, then query docs + graph
```

## Rules

- **Findings only.** No verbatim code mirror. Every claim in `docs/01..10`
  traces to a report section/table/figure; every graph node carries a
  `ref` (report locator) and a `doc` (findings file).
  `docs/11-implementation-decisions.md` is the separate register for
  post-report choices; its nodes use `ref: OpenSpec <change>` and cite
  the report requirement or invariant they serve.
- **Generated files are not edited.** `graph.json`, `graph.md`, and
  `knowledge_base/metadata.json` come from `scripts/build_graph.py`.
  Fix `nodes.json` (structure) or `docs/*.md` (prose), then rebuild.
- **Validation gates** (builder fails otherwise): unique node ids,
  required node fields, doc files exist, edge endpoints exist.
- **TBD honesty.** Values the report deliberately leaves undefined are
  registered in `docs/10-open-decisions-tbd.md` and as `tbd:*` nodes.
  They close through OpenSpec changes in `browser-agent-specs` — update
  docs + nodes in the same change that implements the decision.
- **Refresh cadence.** Rebuild + reinstall (`bash scripts/install.sh`)
  whenever a spec lands, a TBD closes, or the report is superseded
  (Phase II). Teammates pull this repo and re-run the installer.

## Consumers

- **OpenCode skill `browser-kg`** — queries docs (ranked text search) and
  the graph (`--node`, `--neighbors`); cites Report §/Table/Fig.
- **FE development** — `docs/08-development-frontend.md` (client module,
  dashboard surfaces) + `fe:*` graph nodes.
- **Backend development** — `docs/09-development-backend.md` (finding →
  verified backend path map) + `be:*` graph nodes; specs seeded in
  `browser-agent-specs/openspec/specs/{backend,frontend}/`.
