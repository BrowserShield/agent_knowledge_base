# Knowledge graph schema

Generated from `nodes.json` by `../scripts/build_graph.py` — do not edit
`graph.json`/`graph.md` by hand; edit `nodes.json` and rebuild.

## Node fields

| Field | Meaning |
|---|---|
| `id` | Unique id, `<prefix>:<slug>` (e.g. `req:FR3`, `mod:compute-engine`, `tbd:5-similarity-function`) |
| `kind` | Category (below) |
| `title` | Human-readable name |
| `doc` | Findings doc under `knowledge_base/docs/` that explains the node |
| `ref` | Report locator (section / table / figure); post-report decision nodes in `11-implementation-decisions.md` use `OpenSpec <change>` |
| `summary` | One–two sentence finding |

## Kinds

`threat`, `objective`, `literature`, `limitation`, `gap`, `response`,
`requirement`, `constraint`, `assumption`, `module`, `stage`, `indicator`,
`rule`, `decision`, `task`, `interface`, `structure`, `db_store`, `actor`,
`dfd`, `deployment`, `flow`, `failure`, `fe_area`, `be_area`, `tbd`,
`spec_seed`.

## Edge kinds

| Edge | Meaning |
|---|---|
| `motivates` | literature/threat → limitation it exposes |
| `addresses` | objective/response/gap → limitation or gap it closes |
| `implements` | module/spec_seed → requirement it satisfies |
| `contains` | module → its stages/indicators; requirement → sub-requirements |
| `feeds_into` | stage/rule → next stage in the pipeline |
| `delivered_via` | decision → interface that delivers it |
| `stored_in` | structure → DB table / store |
| `depends_on` | runtime or design dependency |
| `maps_to` | module → `fe:*` / `be:*` development area |
| `tbd_fixed_during` | `tbd:*` → owning module (fixed during implementation) |

## Query

Via the skill script (see `../skill/browser-kg/`):

```bash
query_kb.py --node mod:compute-engine
query_kb.py --neighbors rule:low-similarity
```
