---
type: factory-rule
description: "Rules of Engagement, free-tier data hygiene, defense-pairing invariant, and source licensing."
---

# Rules of Engagement & Safety (`ROE.md`)

Every stage, elective, and study session in this workspace follows five non-negotiable rules:

## 1. Authorized Targets Only
- Run offensive exercises **only** against systems explicitly built for practice (`OverTheWire Bandit`, `TryHackMe`, `PortSwigger Web Security Academy`, `OWASP FinBot CTF`, `OWASP Juice Shop`, `DVMCP`, `Dreadnode Crucible`, `flAWS2.cloud`, `KC7 Cyber`, `CyberDefenders`, `BTLO`) or local containers/agents you own.
- Never scan, probe, or send test payloads to third-party websites, employers, schools, or cloud accounts without written authorization and documented scope.
- Bug bounty programs (if explored post-Stage `05`) must be treated strictly within their published scope rules.

## 2. Data Hygiene & Free-Tier API Warning
- Never paste real PII, employer data, passwords, SSH private keys, session cookies, or live API tokens into any LLM prompt, lab notebook, or Git commit.
- **Free Google AI Studio Gemini Flash tier caveat:** Prompts sent on the unpaid API tier may be used to improve Google models. Use synthetic test data and placeholder credentials exclusively.
- Rotate any accidentally committed secret immediately — deleting the line in a follow-up commit does not remove it from Git history.

## 3. Defense Pairing & Public Write-Ups
- Never publish weaponized exploit payloads aimed at live commercial services.
- Pair every lab exploit write-up with: *(a)* mechanism, *(b)* OWASP/ATLAS/CWE mapping, *(c)* why the system obeyed, and *(d)* the deterministic control outside the model that stops it.

## 4. Safe Cost Boundaries
- Core stages `00`–`07` require **$0**. Never attach a credit card or deploy paid cloud resources to pass a core stage check.
- Paid resources stay isolated inside explicit `electives/` warnings (e.g., `clouds-against-humanity` Stage 1 `~$12/mo`) or post-Stage `07` certification gates.

## 5. Attribution & Licensing
- Original curriculum prose in this repo: **CC BY 4.0**; original starter code: **MIT**.
- Respect upstream licenses when quoting or redistributing materials — notably `Linux Journey` (`CC BY-SA 4.0`) and `Anthropic AI Fluency` (`CC BY-NC-SA 4.0`).
