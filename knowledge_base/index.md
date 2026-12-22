# BrowserShield knowledge base — findings index

Source: `documentation/Project Report Final.pdf` — *BrowserShield: A Distributed
Browser Fingerprinting and Fraud Detection Framework*, CSD415 Project Phase I
(design report), October 2026, Model Engineering College (MEC), Thrikkakara,
Kochi — APJ Abdul Kalam Technological University. Authors: Adithyan A S
(MDL23CS015), Akshay B (MDL23CS025), Evaan Antony Philip (MDL23CS071), Hari
Govind N (MDL23CS081). Guide: Kiran Mary Matthew. Coordinator/HoD: Dr Sindhu L.

This KB stores **findings, not code**: why BrowserShield exists, what it must
do, where everything lives, and when things happen — mapped to frontend (`browser-agent-fe`,
not yet created) and backend (`browser-agent-backend`) development.
Every finding cites the report (section / table / figure). Values the report
leaves open are registered as TBDs (`docs/10-open-decisions-tbd.md`) — never invent them.

| Question | Doc | Report |
|---|---|---|
| Why — problem & threats | [01-why-problem-and-threats.md](docs/01-why-problem-and-threats.md) | §1.1, §1.3, §1.5 |
| Why — literature, limitations, gap | [02-why-literature-and-gaps.md](docs/02-why-literature-and-gaps.md) | Ch.2, Tables 2.2–2.3 |
| What — requirements | [03-what-requirements.md](docs/03-what-requirements.md) | Ch.3, Tables 3.4–3.5 |
| What — modules, risk, rules, decisions | [04-what-system-modules.md](docs/04-what-system-modules.md) | §4.1–4.2, Tables 4.1–4.4 |
| What — interfaces & data | [05-what-interfaces-and-data.md](docs/05-what-interfaces-and-data.md) | §4.3–4.4, Tables 4.5–4.9 |
| Where — actors, DFDs, deployment | [06-where-architecture-and-deployment.md](docs/06-where-architecture-and-deployment.md) | §3.2, §4.1, §4.6, Ch.5 |
| When — flow, timing, failures | [07-when-flow-timing-and-failures.md](docs/07-when-flow-timing-and-failures.md) | §4.1.4, §4.2.7, §4.5, Fig. 5.4 |
| Development — frontend | [08-development-frontend.md](docs/08-development-frontend.md) | §4.2.1, §4.2.11, §3.3.1 |
| Development — backend | [09-development-backend.md](docs/09-development-backend.md) | §4.2.2–4.2.10 + repo layout |
| Open decisions (TBD register) | [10-open-decisions-tbd.md](docs/10-open-decisions-tbd.md) | §3.6, §4.2.3, §4.2.4, §4.3 |
| Implementation decisions (after Phase I) | [11-implementation-decisions.md](docs/11-implementation-decisions.md) | OpenSpec `add-ai-investigation-agent` (not a report finding) |

Docs 01–10 summarize report findings and cite report sections, tables and figures. Doc 11 records post-report choices owned by OpenSpec changes; it does not change findings or close a TBD by itself.

Graph: `knowledge_graph/graph.json` (nodes/edges over requirements, modules,
interfaces, literature, TBDs, FE/BE areas, and post-report decisions) — regenerate with
`python3 scripts/build_graph.py`. Query via the `browser-kg` skill
(installs this KB to `~/.browser-kg/kg` if missing).
