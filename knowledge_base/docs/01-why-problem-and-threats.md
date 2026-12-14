# Why — problem and threats (Report §1.1, §1.3, §1.5)

## The gap in today's authentication

Passwords and one-time codes prove only that a correct secret was presented.
They say nothing about **which device** is presenting it, whether the browser
is genuine, or whether a human or a script is behind the request (§1.1).
That blind spot is why account takeover, credential stuffing, automated bots,
browser spoofing and fraudulent transactions from compromised/spoofed devices
remain practical even where credential checks are strong (§1.3 problem statement).

## Threats the system must answer

| Threat | Why it matters |
|---|---|
| Account takeover | Attacker with stolen credentials looks legitimate to password checks. |
| Credential stuffing | Automated replay of breached credential pairs at scale. |
| Automated / headless bots | Scripts mimic browsers; need device-level signals, not secrets. |
| Browser spoofing | Forged browser/environment attributes deceive identity checks. |
| Fraudulent transactions | Compromised or spoofed devices initiate harmful actions. |

## Objectives (§1.5) — the "why success looks like this"

1. Recognise a returning device **without cookies or credentials**, despite minor browser changes.
2. Detect compromised, spoofed and bot-driven activity **in real time**.
3. Make every alert **explainable** to a rule version, signal and threshold.
4. Keep the collection reply **fast** — storage and analysis happen asynchronously.
5. Scale **horizontally** (http/worker replicas over shared PostgreSQL + Redis).
6. Give analysts **AI explanations and natural-language queries**, without letting AI decide.

## The one boundary to never blur

BrowserShield recognises devices and records/delivers decisions; the protected
application enforces them. "Platform decides, application enforces" (§1.2, §2.7,
§4.1.3) is a design principle and a scope boundary — enforcement is out of scope (§1.6).
