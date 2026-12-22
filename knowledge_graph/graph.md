# Knowledge graph — BrowserShield findings

Source: *BrowserShield: A Distributed Browser Fingerprinting and Fraud Detection Framework* (CSD415 Project Phase I (design report), October 2026). Report file `Project Report Final.pdf` in BrowserShield/documentation. 177 nodes, 163 edges. Rebuild: `python3 scripts/build_graph.py`.

## actor (5)

| id | title | report ref | doc |
|---|---|---|---|
| `actor:admin` | Actor: System Administrator (rules/thresholds config, health/queues/workers, re-run archived) | Table 3.1 | 06-where-architecture-and-deployment.md |
| `actor:analyst` | Actor: Security Analyst (alerts/risk, investigate, NL-query AI, override/expire) | Table 3.1 | 06-where-architecture-and-deployment.md |
| `actor:developer` | Actor: Application Developer (integrates client module, reads decision API) | Table 3.1 | 06-where-architecture-and-deployment.md |
| `actor:end-user` | Actor: End User (fingerprinted transparently, no direct interface) | Table 3.1, Fig 4.2 | 06-where-architecture-and-deployment.md |
| `actor:protected-app` | External entity: Protected Web App (enforces decisions) | §3.2.1, Fig 5.1 | 06-where-architecture-and-deployment.md |

## assumption (3)

| id | title | report ref | doc |
|---|---|---|---|
| `assumption:engine-version` | Assumption: engine version recorded on every result ⇒ reproducible (§3.2.6) | §3.2.6 | 03-what-requirements.md |
| `assumption:protected-app` | Assumption: protected app integrates client module, reads decision API, enforces (§3.2.6) | §3.2.6 | 03-what-requirements.md |
| `assumption:stores-llm` | Assumption: PostgreSQL/Redis/(LLM for explanations) reachable; temporary unavailability tolerated (§3.2.6, §4.5) | §3.2.6 | 03-what-requirements.md |

## be_area (10)

| id | title | report ref | doc |
|---|---|---|---|
| `be:admin-audit` | BE (target): /v1/admin/... handlers + audit_log writes | §4.2.11, FR8 | 09-development-backend.md |
| `be:agents-package` | BE (starter): internal/agents super + investigation agents over A2A | OpenSpec add-ai-investigation-agent | 11-implementation-decisions.md |
| `be:ai-job` | BE (target): low-queue AI investigation job, external LLM, no path to decisions | §4.2.8 | 09-development-backend.md |
| `be:compute-service` | BE (target): pure deterministic compute package, engine version recorded | §4.2.3 | 09-development-backend.md |
| `be:decision-delivery-ws` | BE (target): decision API GET /v1/risk/session/{id} + Redis pub/sub → WS push | §4.2.10 | 09-development-backend.md |
| `be:handler-endpoint` | BE (target): POST /v1/fingerprints handler+router, reject 401/429/413/400/415 pre-compute | §4.2.2 | 09-development-backend.md |
| `be:health-existing` | BE (existing): /healthz /readyz /status /docs in internal/router/system.go | verified on disk | 09-development-backend.md |
| `be:jobs-asynq` | BE (target): lib/job asynq tasks (fast critical/default + slow low servers) | Table 4.4 | 09-development-backend.md |
| `be:repository-migrations` | BE (target): pgx repositories + tern migrations for Table 4.9 schema | Table 4.9 | 09-development-backend.md |
| `be:router-middleware` | BE (existing): Echo router + RateLimit/Timeout/bodyLogger + CacheControl/Idempotency middleware | verified on disk | 09-development-backend.md |

## constraint (3)

| id | title | report ref | doc |
|---|---|---|---|
| `constraint:decide-not-enforce` | Constraint: platform decides, application enforces (§1.2, §4.1.3) | §1.2, §4.1.3 | 01-why-problem-and-threats.md |
| `constraint:go-single-binary` | Constraint: one Go binary, http + worker roles (§3.2.5) | §3.2.5 | 03-what-requirements.md |
| `constraint:immutable-rules` | Constraint: rule versions immutable; AI never makes/alters decisions (§3.2.5) | §3.2.5 | 03-what-requirements.md |

## db_store (8)

| id | title | report ref | doc |
|---|---|---|---|
| `db:alerts` | PostgreSQL alerts (alert_id PK, session/decision FKs) | Table 4.9 | 05-what-interfaces-and-data.md |
| `db:audit-log` | PostgreSQL audit_log (id PK, actor/action/target/timestamp) | Table 4.9 | 05-what-interfaces-and-data.md |
| `db:collection-events` | PostgreSQL collection_events (package_id PK) | Table 4.9 | 05-what-interfaces-and-data.md |
| `db:decisions` | PostgreSQL+Redis decisions (decision_id PK, expires_at) | Table 4.9 | 05-what-interfaces-and-data.md |
| `db:fingerprints` | PostgreSQL fingerprints (digest PK) | Table 4.9 | 05-what-interfaces-and-data.md |
| `db:investigations` | PostgreSQL investigations (id PK, session FK, status) | Table 4.9 | 05-what-interfaces-and-data.md |
| `db:rules` | PostgreSQL rules (rule_id+version PK) | Table 4.9 | 05-what-interfaces-and-data.md |
| `db:sessions` | PostgreSQL+Redis sessions (session_id PK, baseline, digest FK) | Table 4.9 | 05-what-interfaces-and-data.md |

## decision (8)

| id | title | report ref | doc |
|---|---|---|---|
| `decision:adk-go-a2a-stack` | New decision: ADK Go v2.11.0 + A2A Go v2.9.0 for the investigation agents | OpenSpec add-ai-investigation-agent | 11-implementation-decisions.md |
| `decision:azure-foundry-openaimodel` | New decision: Azure AI Foundry chat deployment via ADK openaimodel | OpenSpec add-ai-investigation-agent | 11-implementation-decisions.md |
| `decision:investigation-queue-api` | New decision: low queue task ID + pending sweep and admin JSON RPC query route | OpenSpec add-ai-investigation-agent | 11-implementation-decisions.md |
| `decision:investigations-snapshot-schema` | New decision: investigations table with JSONB evidence snapshot and one open per session | OpenSpec add-ai-investigation-agent | 11-implementation-decisions.md |
| `decision:super-investigation-a2a` | New decision: super agent A2A server delegates to investigation specialist over A2A | OpenSpec add-ai-investigation-agent | 11-implementation-decisions.md |
| `outcome:allow` | Decision: Allow (risk < challenge threshold, no high-severity rule) | Table 4.3 | 04-what-system-modules.md |
| `outcome:block` | Decision: Block (risk > high threshold or high-severity rule; alert analyst) | Table 4.3 | 04-what-system-modules.md |
| `outcome:challenge` | Decision: Challenge (mid-band / medium rule / privacy-tool-only; step-up verification) | Table 4.3 | 04-what-system-modules.md |

## deployment (3)

| id | title | report ref | doc |
|---|---|---|---|
| `deploy:http-replicas` | Deployment: http-only replicas scale collection + WS | §4.6 | 06-where-architecture-and-deployment.md |
| `deploy:single-binary` | Deployment: single Go binary, http+worker in one process (default/demo) | §4.6 | 06-where-architecture-and-deployment.md |
| `deploy:worker-replicas` | Deployment: worker-only replicas scale background processing | §4.6 | 06-where-architecture-and-deployment.md |

## dfd (3)

| id | title | report ref | doc |
|---|---|---|---|
| `dfd:l0` | DFD Level 0 context (process 1.0 + 4 external entities) | Fig 5.1 | 06-where-architecture-and-deployment.md |
| `dfd:l1` | DFD Level 1 (processes 1.0–5.0, stores D1–D4) | Fig 5.2 | 06-where-architecture-and-deployment.md |
| `dfd:l2` | DFD Level 2 (expands 2.0 into stages 2.1–2.7) | Fig 5.3 | 06-where-architecture-and-deployment.md |

## failure (6)

| id | title | report ref | doc |
|---|---|---|---|
| `fail:ai-dashboard-down` | Failure: AI/dashboard down → ingestion/scoring/rules continue, explanations later | Table 4.10 | 07-when-flow-timing-and-failures.md |
| `fail:boundary` | Failure: boundary check fails → rejected before computation | Table 4.10 | 07-when-flow-timing-and-failures.md |
| `fail:duplicate-delivery` | Failure: duplicate delivery → one record (package_id PK) | Table 4.10 | 07-when-flow-timing-and-failures.md |
| `fail:failed-task` | Failure: failed task → retry/backoff, archived, admin re-runnable | Table 4.10 | 07-when-flow-timing-and-failures.md |
| `fail:queue-db-down` | Failure: queue/DB down → replies continue, tasks retry, cached decisions served | Table 4.10 | 07-when-flow-timing-and-failures.md |
| `fail:uncertain` | Failure/uncertainty: uncertain → challenge not block; privacy-tool alone never blocks | Table 4.10, §4.2.6 | 07-when-flow-timing-and-failures.md |

## fe_area (2)

| id | title | report ref | doc |
|---|---|---|---|
| `fe:client-module` | FE: client signal-collection module (collect → package → submit → WS) | §4.2.1 | 08-development-frontend.md |
| `fe:dashboard` | FE: role-based dashboard (alerts, decisions, AI panel, admin/ops, audit) | §4.2.11 | 08-development-frontend.md |

## flow (3)

| id | title | report ref | doc |
|---|---|---|---|
| `flow:activity` | Activity flow Fig 5.4 (boundary fail exits; flagged branch → WS → AI → dashboard) | Fig 5.4 | 07-when-flow-timing-and-failures.md |
| `flow:rejection` | Boundary rejection (401/429/413/400/415 before any computation) | Fig 5.4, §4.2.2 | 07-when-flow-timing-and-failures.md |
| `flow:request` | Request flow §4.1.4 (submit → boundary → compute → immediate reply → workers → decision/AI) | §4.1.4 | 07-when-flow-timing-and-failures.md |

## gap (6)

| id | title | report ref | doc |
|---|---|---|---|
| `gap:i-deterministic-compute` | Gap (i): deterministic server-side fingerprint computation | §2.6 | 02-why-literature-and-gaps.md |
| `gap:ii-drift-similarity` | Gap (ii): drift-tolerant similarity | §2.6 | 02-why-literature-and-gaps.md |
| `gap:iii-explainable-rules` | Gap (iii): explainable versioned rule-based scoring | §2.6 | 02-why-literature-and-gaps.md |
| `gap:iv-session-device` | Gap (iv): combined session + device monitoring | §2.6 | 02-why-literature-and-gaps.md |
| `gap:v-ai-investigation` | Gap (v): AI-assisted investigation | §2.6 | 02-why-literature-and-gaps.md |
| `gap:vi-scalable-async` | Gap (vi): scalable asynchronous processing | §2.6 | 02-why-literature-and-gaps.md |

## indicator (4)

| id | title | report ref | doc |
|---|---|---|---|
| `ind:s1-missing` | Risk indicator s1 — missing-feature fraction | Table 4.1 | 04-what-system-modules.md |
| `ind:s2-outofbounds` | Risk indicator s2 — out-of-bounds fraction | Table 4.1 | 04-what-system-modules.md |
| `ind:s3-coverage` | Risk indicator s3 — signal-group coverage shortfall | Table 4.1 | 04-what-system-modules.md |
| `ind:s4-entropy` | Risk indicator s4 — entropy deficit (generic clients score high) | Table 4.1 | 04-what-system-modules.md |

## interface (7)

| id | title | report ref | doc |
|---|---|---|---|
| `iface:admin-api` | /v1/admin/... — dashboard sessions/decisions/rules/audit | Tables 3.2/4.5 | 05-what-interfaces-and-data.md |
| `iface:admin-ws` | WS /v1/admin/ws — dashboard live stream | Tables 3.2/4.5 | 05-what-interfaces-and-data.md |
| `iface:get-risk-session` | GET /v1/risk/session/{id} — app server reads current decision | Tables 3.2/4.5 | 05-what-interfaces-and-data.md |
| `iface:health` | /healthz and /readyz | Tables 3.2/4.5 | 05-what-interfaces-and-data.md |
| `iface:llm-service` | External LLM service (explanations + NL queries) | Tables 3.2/4.5 | 05-what-interfaces-and-data.md |
| `iface:post-fingerprints` | POST /v1/fingerprints — submit package, receive result + last decision | Tables 3.2/4.5 | 05-what-interfaces-and-data.md |
| `iface:ws-session` | WS /v1/ws?session={id} — session.blocked push to client (payload TBD-9) | Tables 3.2/4.5 | 05-what-interfaces-and-data.md |

## limitation (7)

| id | title | report ref | doc |
|---|---|---|---|
| `lim:accuracy-wo-explainability` | Accuracy without explainability | §2.4 | 02-why-literature-and-gaps.md |
| `lim:fp-apart-scoring` | Fingerprinting developed apart from fraud scoring | §2.4 | 02-why-literature-and-gaps.md |
| `lim:labels-history` | Dependence on labels, history and domain features | §2.4 | 02-why-literature-and-gaps.md |
| `lim:linking-wo-scoring` | Linking without fraud detection | §2.4 | 02-why-literature-and-gaps.md |
| `lim:no-distributed` | No distributed processing | §2.4 | 02-why-literature-and-gaps.md |
| `lim:session-device-split` | Session and device monitoring not combined | §2.4 | 02-why-literature-and-gaps.md |
| `lim:small-evals` | Small or simulated evaluations | §2.4 | 02-why-literature-and-gaps.md |

## literature (12)

| id | title | report ref | doc |
|---|---|---|---|
| `lit:1` | [1] Pathirage & Manathunga — ML web bot detection (FingerprintJS + RandomForest) | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:10` | [10] Yang et al. — behavioural fingerprinting + CNN | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:11` | [11] Vanusha et al. — scalper-bot transactional detection (LightGBM) | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:12` | [12] Dave et al. — transaction-history fraud detection (rules + supervised) | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:2` | [2] Aliberti et al. — web user profiling (fingerprint + browsing, fuzzy) | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:3` | [3] Gujar — device fingerprinting for passwordless auth | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:4` | [4] Guri & Fibert — WASM/JS timing fingerprinting | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:5` | [5] Jones — client-side session-hijacking detection (fingerprint + cookie entropy) | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:6` | [6] Ding et al. — TPGAN Tor traffic fingerprinting (TLS 1.3 lengths) | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:7` | [7] Husodo et al. — online anonymity (incognito/proxy/VPN/Tor) | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:8` | [8] Karaçavuşoğlu et al. — entropy-based linking | Table 2.2 | 02-why-literature-and-gaps.md |
| `lit:9` | [9] Şamlıoğlu — ThresholdFP | Table 2.2 | 02-why-literature-and-gaps.md |

## module (12)

| id | title | report ref | doc |
|---|---|---|---|
| `mod:ai-agent` | AI investigation agent — external LLM explains, never decides (§4.2.8) | §4.2.8 | 04-what-system-modules.md |
| `mod:async-workers` | Async workers — Redis/asynq, fast+slow servers, idempotent tasks (§4.2.7) | §4.2.7, Table 4.4 | 04-what-system-modules.md |
| `mod:client-js` | Client JS module — collects & packages signals, never computes (§4.2.1) | §4.2.1 | 04-what-system-modules.md |
| `mod:collection-endpoint` | Collection endpoint — POST /v1/fingerprints, boundary checks, in-process compute, immediate reply (§4.2.2) | §4.2.2 | 04-what-system-modules.md |
| `mod:compute-engine` | Deterministic compute engine — validate/normalise/digest/entropy/risk (§4.2.3) | §4.2.3 | 04-what-system-modules.md |
| `mod:dashboard` | Role-based dashboard — analyst/admin, live WS, audit (§4.2.11) | §4.2.11 | 04-what-system-modules.md |
| `mod:decisions` | Decision logic — Allow/Challenge/Block with evidence & expiry (§4.2.6) | §4.2.6, Table 4.3 | 04-what-system-modules.md |
| `mod:delivery` | Decision delivery — reply headers, decision API, WS push, dashboard (§4.2.10) | §4.2.10 | 04-what-system-modules.md |
| `mod:rules` | Versioned immutable rule engine + dry-run (§4.2.5) | §4.2.5, Table 4.2 | 04-what-system-modules.md |
| `mod:session-monitor` | Session monitor — baseline IP/UA/location + fingerprint continuity (§4.2.6) | §4.2.6 | 04-what-system-modules.md |
| `mod:similarity` | Similarity engine (worker) — score 0–1, changed attributes, matched device (§4.2.4) | §4.2.4 | 04-what-system-modules.md |
| `mod:storage` | Storage — PostgreSQL system of record; Redis queue/cache/pubsub (§4.2.9) | §4.2.9, §4.4.3 | 04-what-system-modules.md |

## objective (6)

| id | title | report ref | doc |
|---|---|---|---|
| `obj:ai-assist` | AI explanations and natural-language queries for analysts | §1.5 | 01-why-problem-and-threats.md |
| `obj:detect-realtime` | Detect compromised/spoofed/bot activity in real time | §1.5 | 01-why-problem-and-threats.md |
| `obj:explainable` | Every alert explainable to rule version, signal and threshold | §1.5 | 01-why-problem-and-threats.md |
| `obj:fast-reply` | Fast collection reply; storage/analysis asynchronous | §1.5 | 01-why-problem-and-threats.md |
| `obj:horizontal-scale` | Horizontal scaling of http and worker replicas over shared PostgreSQL+Redis | §1.5 | 01-why-problem-and-threats.md |
| `obj:recognise-device` | Recognise returning device without cookies/credentials despite minor browser changes | §1.5 | 01-why-problem-and-threats.md |

## requirement (16)

| id | title | report ref | doc |
|---|---|---|---|
| `req:FR1` | FR1 — Collect device signals (FR1.1 list, FR1.2 client never computes, FR1.3 non-invasive device-level only) | §3.5, Table 3.4 | 03-what-requirements.md |
| `req:FR2` | FR2 — Authenticate, rate-limit, integrity/size-check (FR2.1–FR2.4, reject before compute) | §3.5, Table 3.4 | 03-what-requirements.md |
| `req:FR3` | FR3 — Canonical digest, entropy, explainable risk (FR3.1–FR3.5 determinism) | §3.5, Table 3.4 | 03-what-requirements.md |
| `req:FR4` | FR4 — Persist one record per packageID; similarity 0–1 + changed attributes + matched device ID (FR4.1–FR4.2) | §3.5, Table 3.4 | 03-what-requirements.md |
| `req:FR5` | FR5 — Five versioned immutable rules (dry-run) + session monitoring (FR5.1–FR5.4) | §3.5, Table 3.4 | 03-what-requirements.md |
| `req:FR6` | FR6 — Record Allow/Challenge/Block with rule version+evidence; deliver reply/API/WS/dashboard (FR6.1–FR6.3) | §3.5, Table 3.4 | 03-what-requirements.md |
| `req:FR7` | FR7 — AI explanations, mitigation advice, NL queries; AI never decides (FR7.1–FR7.3) | §3.5, Table 3.4 | 03-what-requirements.md |
| `req:FR8` | FR8 — Role-based dashboard, analyst override/expire, audit log (FR8.1–FR8.3) | §3.5, Table 3.4 | 03-what-requirements.md |
| `req:NFR1` | NFR1 — Collection reply never waits for DB/rules/AI | Table 3.5 | 03-what-requirements.md |
| `req:NFR2` | NFR2 — Horizontal http/worker scaling over shared PostgreSQL+Redis | Table 3.5 | 03-what-requirements.md |
| `req:NFR3` | NFR3 — Idempotent retries; ingestion+rules continue if AI/dashboard down | Table 3.5 | 03-what-requirements.md |
| `req:NFR4` | NFR4 — Determinism: same input + engine version ⇒ identical output | Table 3.5 | 03-what-requirements.md |
| `req:NFR5` | NFR5 — Explainability: trace to rule version, signal, threshold | Table 3.5 | 03-what-requirements.md |
| `req:NFR6` | NFR6 — Security: HTTPS, auth, rate-limit, integrity, 1 MiB cap | Table 3.5 | 03-what-requirements.md |
| `req:NFR7` | NFR7 — Privacy: device-level signals only, no extensions/native software | Table 3.5 | 03-what-requirements.md |
| `req:NFR8` | NFR8 — Portability: Linux/Docker server, any modern browser client | Table 3.5 | 03-what-requirements.md |

## response (6)

| id | title | report ref | doc |
|---|---|---|---|
| `resp:distributed-async` | Response: Redis/asynq, idempotent retries/backoff, horizontal http+worker over shared PG+Redis | Table 2.3 | 02-why-literature-and-gaps.md |
| `resp:drift-similarity` | Response: similarity 0–1 consumed by the low-similarity rule | Table 2.3 | 02-why-literature-and-gaps.md |
| `resp:explainability` | Response: weighted named indicators + decision records ruleID/version/reason/evidence; AI explains, never decides | Table 2.3 | 02-why-literature-and-gaps.md |
| `resp:no-history-labels` | Response: device signals only, deterministic rules, no history/labels | Table 2.3 | 02-why-literature-and-gaps.md |
| `resp:one-pipeline` | Response: fingerprinting + scoring in one pipeline (digests/entropy/similarity → risk + rules) | Table 2.3 | 02-why-literature-and-gaps.md |
| `resp:session-monitor` | Response: session baseline correlated with fingerprint continuity | Table 2.3 | 02-why-literature-and-gaps.md |

## rule (5)

| id | title | report ref | doc |
|---|---|---|---|
| `rule:automation-signature` | Rule: known automation signature (matched signals/headless) | Table 4.2 | 04-what-system-modules.md |
| `rule:excessive-logins` | Rule: excessive login attempts (count + window per account/IP) | Table 4.2 | 04-what-system-modules.md |
| `rule:frequent-device-change` | Rule: frequent device change (digests + window) | Table 4.2 | 04-what-system-modules.md |
| `rule:impossible-travel` | Rule: impossible travel (locations + timestamps) | Table 4.2 | 04-what-system-modules.md |
| `rule:low-similarity` | Rule: low similarity on known account (similarity score) | Table 4.2 | 04-what-system-modules.md |

## spec_seed (2)

| id | title | report ref | doc |
|---|---|---|---|
| `spec:client-signal-collection` | Spec seed: frontend client-signal-collection (FR1 slice) | browser-agent-specs | 08-development-frontend.md |
| `spec:fingerprint-collection` | Spec seed: backend fingerprint-collection (FR1–FR3 slice) | browser-agent-specs | 09-development-backend.md |

## stage (7)

| id | title | report ref | doc |
|---|---|---|---|
| `stage:digest` | DFD 2.3 Compute canonical digest (+ core digest) | Fig 5.3 | 06-where-architecture-and-deployment.md |
| `stage:entropy` | DFD 2.4 Compute entropy (per-feature + aggregate) | Fig 5.3 | 06-where-architecture-and-deployment.md |
| `stage:normalise` | DFD 2.2 Normalise & range-check (out-of-bounds → indicators) | Fig 5.3 | 06-where-architecture-and-deployment.md |
| `stage:persist` | DFD 2.6 Persist fingerprint (async, packageID idempotent) | Fig 5.3 | 06-where-architecture-and-deployment.md |
| `stage:risk` | DFD 2.5 Compute risk score (weights config) → reply | Fig 5.3 | 06-where-architecture-and-deployment.md |
| `stage:similarity` | DFD 2.7 Score similarity vs stored fingerprints (async) | Fig 5.3 | 06-where-architecture-and-deployment.md |
| `stage:validate` | DFD 2.1 Validate (missing features → indicators) | Fig 5.3 | 06-where-architecture-and-deployment.md |

## structure (11)

| id | title | report ref | doc |
|---|---|---|---|
| `struct:alert-record` | AlertRecord (decision link, outcome, risk, rule hits, AI explanation, recommendation, analyst status) | Table 4.7 | 05-what-interfaces-and-data.md |
| `struct:audit-log` | AuditLog (actor, action, target, timestamp) | Table 4.7 | 05-what-interfaces-and-data.md |
| `struct:collection-event` | CollectionEvent (packageID PK, digests, normalised signals, risk, entropy, engine + client versions, times) | Table 4.7 | 05-what-interfaces-and-data.md |
| `struct:decision-record` | DecisionRecord (outcome, ruleID+version, reason, evidence, packageIDs, engine version, dry-run, expiry) | Table 4.7 | 05-what-interfaces-and-data.md |
| `struct:fingerprint-record` | FingerprintRecord (canonical digest, normalised signals, entropies, engine version, first/last seen) | Table 4.7 | 05-what-interfaces-and-data.md |
| `struct:investigation-record` | InvestigationRecord (session, requester, status, summary, model ID, times) | Table 4.7 | 05-what-interfaces-and-data.md |
| `struct:risk-assessment` | RiskAssessment (score, per-indicator contributions, engine version) | Table 4.7 | 05-what-interfaces-and-data.md |
| `struct:rule` | Rule (ruleID, version, condition, severity, state — never edited) | Table 4.7 | 05-what-interfaces-and-data.md |
| `struct:rule-evaluation` | RuleEvaluation (ruleID, version, fired, severity, evidence) | Table 4.7 | 05-what-interfaces-and-data.md |
| `struct:session-record` | SessionRecord (baseline IP/UA/location, linked digest, anomaly flags, status) | Table 4.7 | 05-what-interfaces-and-data.md |
| `struct:similarity-result` | SimilarityResult (compared digest, score 0–1, changed attributes, matched device ID) | Table 4.7 | 05-what-interfaces-and-data.md |

## task (6)

| id | title | report ref | doc |
|---|---|---|---|
| `task:ai-investigation` | Task: AI investigation (low, max one open per session) | Table 4.4 | 07-when-flow-timing-and-failures.md |
| `task:evaluate-rules` | Task: evaluate rules (critical, session+ruleVersion+package) | Table 4.4 | 07-when-flow-timing-and-failures.md |
| `task:expire-decision` | Task: expire decision (critical, state-checked before write) | Table 4.4 | 07-when-flow-timing-and-failures.md |
| `task:match-similarity` | Task: match similarity (default, session+digest) | Table 4.4 | 07-when-flow-timing-and-failures.md |
| `task:notify-email` | Task: notify email (low, message-key idempotency) | Table 4.4 | 07-when-flow-timing-and-failures.md |
| `task:persist` | Task: persist collection (default queue, idempotency = packageID) | Table 4.4 | 07-when-flow-timing-and-failures.md |

## tbd (12)

| id | title | report ref | doc |
|---|---|---|---|
| `tbd:1-risk-weights` | TBD-1: risk weights w₁…w₄ (calibrated during evaluation) | §4.2.3 | 10-open-decisions-tbd.md |
| `tbd:10-dashboard-auth` | TBD-10: dashboard auth/role model | §4.3 | 10-open-decisions-tbd.md |
| `tbd:11-json-schema` | TBD-11: stable JSON schema (signal package + decision) | §4.3 | 10-open-decisions-tbd.md |
| `tbd:12-numeric-targets` | TBD-12: numeric latency/throughput targets (not fixed in Phase I) | §3.6 | 10-open-decisions-tbd.md |
| `tbd:2-coverage-conversion` | TBD-2: coverage-shortfall conversion for s3 | §4.2.3 | 10-open-decisions-tbd.md |
| `tbd:3-weight-normalisation` | TBD-3: weight normalisation procedure | §4.2.3 | 10-open-decisions-tbd.md |
| `tbd:4-entropy-estimator` | TBD-4: entropy estimator (per-feature + aggregate) | §4.2.3 | 10-open-decisions-tbd.md |
| `tbd:5-similarity-function` | TBD-5: precise similarity function (candidates [8] entropy-weighted, [9] ThresholdFP) | §4.2.4 | 10-open-decisions-tbd.md |
| `tbd:6-field-names` | TBD-6: request/response field names | §4.3 | 10-open-decisions-tbd.md |
| `tbd:7-auth-scheme` | TBD-7: authentication scheme (API-key/token example only) | §4.3 | 10-open-decisions-tbd.md |
| `tbd:8-header-names` | TBD-8: decision header names | §4.3 | 10-open-decisions-tbd.md |
| `tbd:9-ws-payload` | TBD-9: session.blocked payload format | §4.3 | 10-open-decisions-tbd.md |

## threat (4)

| id | title | report ref | doc |
|---|---|---|---|
| `threat:account-takeover` | Account takeover | §1.1 | 01-why-problem-and-threats.md |
| `threat:bots` | Automated / headless bots | §1.1 | 01-why-problem-and-threats.md |
| `threat:credential-stuffing` | Credential stuffing | §1.1 | 01-why-problem-and-threats.md |
| `threat:spoofed-fraud` | Browser spoofing & fraudulent transactions from compromised devices | §1.1, §1.3 | 01-why-problem-and-threats.md |

## Edges

| from | relation | to |
|---|---|---|
| `lit:8` | motivates | `lim:linking-wo-scoring` |
| `lit:9` | motivates | `lim:linking-wo-scoring` |
| `lit:1` | motivates | `lim:labels-history` |
| `lit:1` | motivates | `lim:accuracy-wo-explainability` |
| `lit:2` | motivates | `lim:labels-history` |
| `lit:10` | motivates | `lim:labels-history` |
| `lit:11` | motivates | `lim:small-evals` |
| `lit:12` | motivates | `lim:labels-history` |
| `lit:5` | motivates | `lim:session-device-split` |
| `lit:6` | motivates | `lim:small-evals` |
| `gap:i-deterministic-compute` | addresses | `lim:fp-apart-scoring` |
| `gap:ii-drift-similarity` | addresses | `lim:linking-wo-scoring` |
| `gap:iii-explainable-rules` | addresses | `lim:accuracy-wo-explainability` |
| `gap:iv-session-device` | addresses | `lim:session-device-split` |
| `gap:vi-scalable-async` | addresses | `lim:no-distributed` |
| `resp:explainability` | addresses | `gap:iii-explainable-rules` |
| `resp:explainability` | addresses | `gap:v-ai-investigation` |
| `resp:one-pipeline` | addresses | `gap:i-deterministic-compute` |
| `resp:drift-similarity` | addresses | `gap:ii-drift-similarity` |
| `resp:session-monitor` | addresses | `gap:iv-session-device` |
| `resp:distributed-async` | addresses | `gap:vi-scalable-async` |
| `resp:no-history-labels` | addresses | `lim:labels-history` |
| `threat:account-takeover` | motivates | `obj:detect-realtime` |
| `threat:credential-stuffing` | motivates | `obj:recognise-device` |
| `threat:bots` | motivates | `obj:detect-realtime` |
| `threat:spoofed-fraud` | motivates | `constraint:decide-not-enforce` |
| `obj:recognise-device` | addresses | `gap:ii-drift-similarity` |
| `obj:explainable` | addresses | `gap:iii-explainable-rules` |
| `obj:fast-reply` | addresses | `gap:vi-scalable-async` |
| `obj:ai-assist` | addresses | `gap:v-ai-investigation` |
| `mod:client-js` | implements | `req:FR1` |
| `mod:collection-endpoint` | implements | `req:FR2` |
| `mod:compute-engine` | implements | `req:FR3` |
| `mod:similarity` | implements | `req:FR4` |
| `mod:async-workers` | implements | `req:FR4` |
| `mod:rules` | implements | `req:FR5` |
| `mod:session-monitor` | implements | `req:FR5` |
| `mod:decisions` | implements | `req:FR6` |
| `mod:delivery` | implements | `req:FR6` |
| `mod:ai-agent` | implements | `req:FR7` |
| `mod:dashboard` | implements | `req:FR8` |
| `mod:compute-engine` | implements | `req:NFR4` |
| `mod:collection-endpoint` | implements | `req:NFR1` |
| `mod:async-workers` | implements | `req:NFR3` |
| `mod:decisions` | implements | `req:NFR5` |
| `mod:client-js` | implements | `req:NFR7` |
| `deploy:single-binary` | implements | `constraint:go-single-binary` |
| `mod:rules` | implements | `constraint:immutable-rules` |
| `mod:ai-agent` | implements | `constraint:immutable-rules` |
| `mod:decisions` | implements | `constraint:decide-not-enforce` |
| `actor:protected-app` | depends_on | `assumption:protected-app` |
| `mod:compute-engine` | contains | `stage:validate` |
| `mod:compute-engine` | contains | `stage:normalise` |
| `mod:compute-engine` | contains | `stage:digest` |
| `mod:compute-engine` | contains | `stage:entropy` |
| `mod:compute-engine` | contains | `stage:risk` |
| `mod:compute-engine` | contains | `ind:s1-missing` |
| `mod:compute-engine` | contains | `ind:s2-outofbounds` |
| `mod:compute-engine` | contains | `ind:s3-coverage` |
| `mod:compute-engine` | contains | `ind:s4-entropy` |
| `mod:rules` | contains | `rule:impossible-travel` |
| `mod:rules` | contains | `rule:frequent-device-change` |
| `mod:rules` | contains | `rule:excessive-logins` |
| `mod:rules` | contains | `rule:automation-signature` |
| `mod:rules` | contains | `rule:low-similarity` |
| `mod:decisions` | contains | `outcome:allow` |
| `mod:decisions` | contains | `outcome:challenge` |
| `mod:decisions` | contains | `outcome:block` |
| `mod:async-workers` | contains | `task:persist` |
| `mod:async-workers` | contains | `task:match-similarity` |
| `mod:async-workers` | contains | `task:evaluate-rules` |
| `mod:async-workers` | contains | `task:expire-decision` |
| `mod:async-workers` | contains | `task:ai-investigation` |
| `mod:async-workers` | contains | `task:notify-email` |
| `stage:validate` | feeds_into | `stage:normalise` |
| `stage:normalise` | feeds_into | `stage:digest` |
| `stage:digest` | feeds_into | `stage:entropy` |
| `stage:entropy` | feeds_into | `stage:risk` |
| `stage:risk` | feeds_into | `stage:persist` |
| `stage:persist` | feeds_into | `stage:similarity` |
| `stage:similarity` | feeds_into | `rule:low-similarity` |
| `ind:s1-missing` | feeds_into | `stage:risk` |
| `ind:s2-outofbounds` | feeds_into | `stage:risk` |
| `ind:s3-coverage` | feeds_into | `stage:risk` |
| `ind:s4-entropy` | feeds_into | `stage:risk` |
| `rule:impossible-travel` | feeds_into | `mod:decisions` |
| `rule:frequent-device-change` | feeds_into | `mod:decisions` |
| `rule:excessive-logins` | feeds_into | `mod:decisions` |
| `rule:automation-signature` | feeds_into | `mod:decisions` |
| `rule:low-similarity` | feeds_into | `mod:decisions` |
| `mod:similarity` | feeds_into | `mod:session-monitor` |
| `iface:post-fingerprints` | feeds_into | `task:persist` |
| `outcome:allow` | delivered_via | `iface:get-risk-session` |
| `outcome:challenge` | delivered_via | `iface:get-risk-session` |
| `outcome:block` | delivered_via | `iface:ws-session` |
| `outcome:block` | delivered_via | `iface:get-risk-session` |
| `mod:decisions` | delivered_via | `iface:admin-api` |
| `struct:collection-event` | stored_in | `db:collection-events` |
| `struct:fingerprint-record` | stored_in | `db:fingerprints` |
| `struct:session-record` | stored_in | `db:sessions` |
| `struct:rule` | stored_in | `db:rules` |
| `struct:decision-record` | stored_in | `db:decisions` |
| `struct:alert-record` | stored_in | `db:alerts` |
| `struct:investigation-record` | stored_in | `db:investigations` |
| `struct:audit-log` | stored_in | `db:audit-log` |
| `struct:risk-assessment` | stored_in | `db:collection-events` |
| `dfd:l2` | contains | `stage:validate` |
| `dfd:l2` | contains | `stage:similarity` |
| `dfd:l1` | contains | `dfd:l2` |
| `flow:activity` | contains | `flow:rejection` |
| `flow:rejection` | delivered_via | `iface:post-fingerprints` |
| `deploy:single-binary` | contains | `mod:collection-endpoint` |
| `deploy:single-binary` | contains | `mod:async-workers` |
| `deploy:http-replicas` | contains | `mod:collection-endpoint` |
| `deploy:worker-replicas` | contains | `mod:async-workers` |
| `actor:analyst` | depends_on | `mod:dashboard` |
| `actor:admin` | depends_on | `mod:dashboard` |
| `actor:developer` | depends_on | `iface:get-risk-session` |
| `actor:end-user` | depends_on | `fe:client-module` |
| `fail:queue-db-down` | depends_on | `mod:async-workers` |
| `fail:ai-dashboard-down` | depends_on | `mod:ai-agent` |
| `fail:duplicate-delivery` | depends_on | `db:collection-events` |
| `fail:failed-task` | depends_on | `mod:async-workers` |
| `fail:boundary` | depends_on | `flow:rejection` |
| `fail:uncertain` | maps_to | `outcome:challenge` |
| `mod:client-js` | maps_to | `fe:client-module` |
| `mod:dashboard` | maps_to | `fe:dashboard` |
| `mod:ai-agent` | maps_to | `fe:dashboard` |
| `mod:collection-endpoint` | maps_to | `be:handler-endpoint` |
| `mod:compute-engine` | maps_to | `be:compute-service` |
| `mod:storage` | maps_to | `be:repository-migrations` |
| `mod:async-workers` | maps_to | `be:jobs-asynq` |
| `mod:delivery` | maps_to | `be:decision-delivery-ws` |
| `mod:ai-agent` | maps_to | `be:ai-job` |
| `mod:dashboard` | maps_to | `be:admin-audit` |
| `iface:health` | maps_to | `be:health-existing` |
| `req:FR2` | maps_to | `be:router-middleware` |
| `tbd:1-risk-weights` | tbd_fixed_during | `mod:compute-engine` |
| `tbd:2-coverage-conversion` | tbd_fixed_during | `mod:compute-engine` |
| `tbd:3-weight-normalisation` | tbd_fixed_during | `mod:compute-engine` |
| `tbd:4-entropy-estimator` | tbd_fixed_during | `mod:compute-engine` |
| `tbd:5-similarity-function` | tbd_fixed_during | `mod:similarity` |
| `tbd:6-field-names` | tbd_fixed_during | `mod:collection-endpoint` |
| `tbd:7-auth-scheme` | tbd_fixed_during | `mod:collection-endpoint` |
| `tbd:8-header-names` | tbd_fixed_during | `mod:delivery` |
| `tbd:9-ws-payload` | tbd_fixed_during | `mod:delivery` |
| `tbd:10-dashboard-auth` | tbd_fixed_during | `mod:dashboard` |
| `tbd:11-json-schema` | tbd_fixed_during | `mod:client-js` |
| `tbd:12-numeric-targets` | tbd_fixed_during | `mod:collection-endpoint` |
| `spec:fingerprint-collection` | implements | `mod:collection-endpoint` |
| `spec:client-signal-collection` | implements | `fe:client-module` |
| `task:persist` | implements | `stage:persist` |
| `task:match-similarity` | implements | `stage:similarity` |
| `task:evaluate-rules` | implements | `mod:rules` |
| `task:ai-investigation` | implements | `mod:ai-agent` |
| `assumption:stores-llm` | depends_on | `fail:queue-db-down` |
| `assumption:engine-version` | depends_on | `req:NFR4` |
| `mod:ai-agent` | maps_to | `be:agents-package` |
| `mod:ai-agent` | maps_to | `decision:adk-go-a2a-stack` |
| `mod:ai-agent` | maps_to | `decision:super-investigation-a2a` |
| `mod:ai-agent` | maps_to | `decision:azure-foundry-openaimodel` |
| `mod:ai-agent` | maps_to | `decision:investigations-snapshot-schema` |
| `mod:ai-agent` | maps_to | `decision:investigation-queue-api` |
