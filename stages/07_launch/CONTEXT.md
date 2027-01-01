---
title: "07_launch — Specialized Lane & Portfolio Launch (Core Artefact #4)"
description: "Ship one specialized lane capstone, polish your 3-layer GitHub portfolio, and apply conditional cert gates ($0 default)."
type: stage
stage: 07_launch
cost: "$0 default (optional post-Stage 07 certs)"
hours: "Fast 15h | Std 16h | Slow 18h"
---

# 07_launch — Specialized Lane & Portfolio Launch (**Core Artefact `#4`**)

One job: pick **one** hiring lane, ship its capstone artefact, polish your portfolio, and enter the weekly market/community loop.

## Inputs
- Working (this run): `../06_defend-ci/output/agent-v2/`
- Working (this run): `../06_defend-ci/output/detections/`
- Reference (every run): `../../_shared/ROE.md`
- Reference (every run): `../../_shared/pacing-matrix.md`

Do NOT load: `_archive/` or `_handoff/` *(optional post-Stage `07` extensions live in `../../electives/`)*.

## Process
1. **Pick ONE lane** (by Stage `01` fit + Stage `06` energy) and ship **Core Artefact `#4`**:
   - **AppSec / AI Product Security (`fast-14w` default):** Clear *GitHub Skills — Secure Code Game Season 2* (https://github.com/skills/secure-code-game, free Codespaces quota; note Seasons 3–4 are paused) and publish a CodeQL fix PR / advisory.
   - **AI Red Team / Offensive:** Automated *Microsoft PyRIT* (https://github.com/microsoft/PyRIT) multi-turn notebook against *Dreadnode Crucible* (https://crucible.dreadnode.io) + `garak` report.
   - **Defensive / SOC / Analyst:** *flAWS2.cloud* Attacker + Defender tracks (http://flaws2.cloud/) + 2 Tier-2 IR reports + Python alert-enrichment script.
   - **GRC / AI Governance:** `NIST AI 600-1` + `ISO/IEC 42001` control matrix (`OWASP AI Exchange`), AI/MCP Acceptable Use Policy, audit review of Stage `06` CI outputs, and Go/No-Go Launch Memo.
2. **3-layer GitHub portfolio polish:** One shareable root link answering *"here is what I built, broke in a lab, fixed, and measured."* Label vendor course badges honestly as **completion badges**, not professional certifications.
3. **Conditional certification gate ($0 default):** Test ~30 targeted applications first. Only pay if job ads actively filter:
   - SOC/Cloud value pick: Microsoft `SC-200` / `AZ-500` (~$165 USD)
   - Generalist HR filter: CompTIA `Security+ SY0-801` (~$395 reseller; free videos: https://www.professormesser.com/sy0-801-certification-course/)
   - Year-2 AppSec/Pentest: PortSwigger `BSCP` ($598 USD w/ Burp Pro: https://portswigger.net/web-security/certification)
4. **Community & weekly loop (Metro Vancouver / remote):** 1 lab + 1 write-up + 5 targeted applications + 1 community touch (`OWASP Vancouver`, `ISACA Vancouver`: https://engage.isaca.org/vancouverchapter/events/eventdescription?CalendarEventKey=3cab0f16-9f22-4860-8a92-01a0109388f9&CommunityKey=7ccf56df-771f-43ce-a1e3-5340f9d291e0&Home=%2Fevents%2Fcalendar, `BSides Vancouver` June 6–7, 2027: https://www.bsidesvancouver.com/).

## Outputs
- `lane-capstone/` (**Core Artefact `#4`**) → `output/`
- `portfolio-index.md` → `output/`
- `check.md` → `./check.md`

## Check
Final human gate: confirm one shareable portfolio link unites Core Artefacts `#1`–`#4`, badges are labeled honestly, and zero unapproved paid certs were front-loaded. Write `pass` / `fail: <why>` in `check.md` and mark `STATUS.md` complete (or detour into an elective in `../../electives/`).
