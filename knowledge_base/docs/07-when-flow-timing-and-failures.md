# When — flow, timing, failures (Report §4.1.4, §4.2.7, §4.5, Fig. 5.4)

## Request flow (§4.1.4) — what happens in what order

1. Client submits a signal package over HTTPS.
2. Endpoint authenticates and checks rate limit, size (1 MiB), integrity.
3. Compute engine derives digests, entropy and risk **in-process**.
4. Reply is sent **immediately**: result + last known session decision.
5. Workers persist, score similarity, evaluate rules, monitor the session.
6. Decision is recorded and delivered; flagged sessions get an AI explanation.

Activity diagram (Fig. 5.4): collect+submit → boundary checks fail? reject
401/429/413/400/415 and end → compute in-process → reply → enqueue persist →
worker: persist + similarity + rules + session monitor → flagged? No → store,
no alert. Yes → record decision+evidence, publish, WS-push to client, AI
explanation+recommendation, dashboard alert.

## Async timing (Table 4.4) — priorities and idempotency

| Task | Queue | Idempotency / key |
|---|---|---|
| Persist collection | default | package ID |
| Match similarity | default | session + digest |
| Evaluate rules | critical | session + rule version + package |
| Expire decision | critical | state checked before write |
| AI investigation | low | one open per session |
| Notify email | low | message key |

Two asynq servers: fast (critical+default) and slow (low) so slow LLM calls
never starve rule evaluation. At-least-once delivery, retries with backoff,
archived tasks re-runnable by admins; deterministic compute + idempotency keys
prevent duplicates. Decisions carry an expiry; engine version is recorded on
every result and rule versions are immutable, so any past decision stays
exactly reproducible/auditable.

## When things fail (Table 4.10, §4.5)

| Failure | System behaviour |
|---|---|
| Queue or DB down | Replies continue; tasks retry; cached (Redis) decisions are served. |
| AI agent / dashboard down | Ingestion, scoring and rules continue; explanations follow later. |
| Duplicate delivery | Exactly one record — package ID is the collection-event PK. |
| Uncertain assessment | Challenge, not block; privacy-tool use alone is never blocked. |
| Failed task | Retry with backoff; archived tasks can be re-run by an admin. |
| Boundary check failure | Rejected before computation (401/429/413/400/415). |

## Project timing

This report is the **Phase I design baseline** (Oct 2026): requirements (Ch.3),
architecture + detailed design (Ch.4), DFDs/activity diagram (Ch.5).
Implementation and experimental evaluation are the **next phase** — abstract and
Ch.6 say so explicitly. Numeric latency/throughput targets are not fixed in
Phase I (§3.6); weights, conversions, thresholds and schemas are fixed during
implementation — see `10-open-decisions-tbd.md`.
