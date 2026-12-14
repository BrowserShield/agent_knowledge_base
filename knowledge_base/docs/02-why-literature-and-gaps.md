# Why — literature, limitations, research gap (Report Ch.2)

## Survey groups (§2.2, Table 2.2)

| Refs | Approach | Finding / limitation relevant to BrowserShield |
|---|---|---|
| [8] Karaçavuşoğlu et al., entropy-weighted similarity (BalkanCom 2026); [9] Şamlıoğlu & Bilge, ThresholdFP difference score (IEEE Access 2025) | Fingerprint linking across browser changes | Both are *linking only* — no fraud scoring. Candidates for our similarity function (§4.2.4), not adopted yet. |
| [1] Pathirage & Manathunga, FingerprintJS + RandomForest bot detection (ICAC 2024); [4] Guri & Fibert, WASM/JS timing (COMPSAC 2026) | ML bot classification; timing side-channels | [1] needs labelled data and is sensitive to browser updates — reason we use deterministic rules. [4] separates Chromium vs not, nothing more. |
| [6] Ding et al., TLS 1.3 length vectors (CSCWD 2026); [7] Husodo et al., anonymity under incognito/proxy/VPN/Tor (2025) | Encrypted-traffic / privacy analysis | Small datasets; privacy-tool effects must not be treated as fraud (fairness, §4.2.6). |
| [2] Aliberti et al., fingerprint + browsing fuzzy profiling (SMC 2024); [10] Yang et al., behavioural + CNN | Behavioural / history profiling | Needs browsing history (privacy cost); [10] accuracy falls to 63.9% at 10k samples and uses no device signals — we deliberately collect device-level signals only. |
| [3] Gujar & Sheikh, device matching for passwordless auth (GCCIT 2024); [5] Jones, session baseline + cookie entropy (ICISETSD 2026) | Device/session matching | [3] drift and privacy concerns; [5] is client-side session-only and false-alarms on network change — motivates server-side session+fingerprint continuity (§4.2.6). |
| [11] Vanusha et al., scalper-bot LightGBM (2026); [12] Dave et al., transaction-history rules (ICTBIG 2025) | Transaction-domain fraud models | Simulated/domain-specific; fingerprint only a minor feature in [12] — motivating scoring *from* fingerprints. |

## Limitations found (§2.4)

1. Linking without fraud detection. 2. Dependence on labels/history/domain features.
3. Accuracy without explainability. 4. Fingerprinting kept apart from fraud scoring.
5. Session and device monitoring not combined. 6. No distributed processing.
7. Small or simulated evaluations.

## Research gap (§2.6) and the design response (Table 2.3)

No surveyed work combines: (i) deterministic server-side fingerprint computation,
(ii) drift-tolerant similarity, (iii) explainable versioned rule-based scoring,
(iv) session + device monitoring, (v) AI-assisted investigation, (vi) scalable
asynchronous processing. BrowserShield's Phase I design answers point-for-point:

| Gap | Design response (where) |
|---|---|
| Explainability | Weighted named indicators; every decision records rule ID/version, reason, evidence; AI explains, never decides (§4.2.3, §4.2.5, §4.2.8). |
| Fingerprinting ≠ scoring | One pipeline: digests/entropy/similarity feed risk score and rules (§4.2.3–4.2.5). |
| Session/device silos | Session monitor correlates baseline anomalies with fingerprint continuity — Wi-Fi→mobile-data is not hijacking if the fingerprint is continuous (§4.2.6). |
| No distributed processing | Redis/asynq workers, idempotent tasks, retries/backoff, horizontal http/worker replicas (§4.2.7, §4.6). |
| Labels/history dependence | Device signals only, deterministic rules — no browsing history, no trained classifier (§1.6, §4.7). |
| Drift after updates | Similarity score 0–1 tolerant of minor changes; used by the low-similarity rule, never inside risk (§4.2.3–4.2.4). |
