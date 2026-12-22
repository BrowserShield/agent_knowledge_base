# 10 — Open decisions register (Phase I TBDs)

> These are **deliberately undecided** in the Phase I report. "Fixed during implementation" is the report's own wording (§4.2.3, §4.2.4, §4.3, §3.6). Until each is decided via an OpenSpec change in `browser-agent-specs`, code and specs must treat it as open — never invent a value and present it as report-derived.

| # | Open decision | Report source | What Phase I does say | Candidates / options named in report |
|---|---|---|---|---|
| TBD-1 | Risk weights `w₁…w₄` (sum=1) | §4.2.3, Table 4.1 | Weights are configurable; defaults to be **calibrated during evaluation** | — (evaluation-driven) |
| TBD-2 | Coverage-shortfall conversion (expected-groups-present → s3) | §4.2.3 | s3 definition exists (share of expected signal groups present); conversion fixed during implementation | — |
| TBD-3 | Weight normalisation procedure | §4.2.3 | Fixed during implementation | — |
| TBD-4 | Entropy estimator (per-feature + aggregate) | §4.2.3 | Estimator fixed during implementation; entropy-deficit indicator s4 depends on it | — |
| TBD-5 | Precise similarity function | §4.2.4 | Score 0–1, changed attributes, matched device ID required; function **not fixed** in Phase I | Entropy-weighted similarity [8]; ThresholdFP difference score [9] |
| TBD-6 | Request/response field names for `POST /v1/fingerprints` | §4.3 | Proposed, not yet implemented; deliberately undefined | — |
| TBD-7 | Authentication scheme (API-key/token) | §4.3 | Example given only ("API-key/token"); TBD | API key **or** token (example, not chosen) |
| TBD-8 | Decision header names (reply + headers channel) | §4.3 | Headers are a named delivery channel (§4.2.10); names TBD | — |
| TBD-9 | `session.blocked` WebSocket payload format | §4.3 | Event name + fields exist (Table 4.7 DecisionRecord); wire format TBD | — |
| TBD-10 | Dashboard authentication / role model | §4.3 | Roles exist (Analyst/Admin, Table 3.1); auth model TBD | — |
| TBD-11 | Stable JSON schema for signal package + decision | §4.3 | Package = signals + packageID, ≤1 MiB; schema TBD | — |
| TBD-12 | Numeric latency/throughput targets | §3.6 | **Not fixed in Phase I**; targets guide implementation + future verification | Measured in next phase |

## Decision rules that *are* fixed (context for the TBDs)

- Uncertain cases → **challenge, not block**; privacy-tool use alone → max **challenge** (§4.2.6). Submitting teams must not "resolve" this while deciding TBD thresholds.
- Allow/Challenge/Block thresholds are **configurable** (§4.2.6) — values are implementation calibration, like TBD-1.
- New rule versions are **immutable** from day one (FR5.2), whatever TBD-6/11 schemas land.
- AI authority stays bounded (FR7.3) and enforcement stays with the protected app (§4.1.3) regardless of TBD outcomes.

## How to close a TBD

1. Open an OpenSpec change in `browser-agent-specs` (store-only wiring from FE/BE; propose → apply → archive).
2. Record the decision + rationale in the change; update this register (mark closed, link the change).
3. Only then implement — the specs store is the source of truth; this KB doc follows it.

Related: [03-what-requirements.md](03-what-requirements.md) (constraints/assumptions), [07-when-flow-timing-and-failures.md](07-when-flow-timing-and-failures.md) (Phase I timing: implementation + evaluation are next phase).

## Post-Phase I decisions (not TBD closures)

OpenSpec change `add-ai-investigation-agent` made new implementation decisions for the investigation agent: ADK Go and A2A topology, Azure AI Foundry model wiring, the `investigations` table shape, low queue handling and the admin query API. They are recorded in [11-implementation-decisions.md](11-implementation-decisions.md) and are not Phase I report findings.

TBD-10 remains open: the new admin investigation routes reuse the existing authenticated middleware, and the exact admin role rule is not decided by this change. TBD-6, TBD-7, TBD-11 and TBD-12 also remain open.
