---
title: "ai-hacking — Offensive AI Security Delta Sprint ($0)"
description: "Karpathy LLM intro, garak/Promptfoo/PyRIT comparison, and reusable red-team harness ($0)."
type: elective
elective: ai-hacking
cost: "$0 (free Gemini Flash / local Ollama quotas)"
hardware_tier: "laptop-8gb"
lanes: "red-team,appsec"
unlock: "After Core Stage 04_threat-model or 06_defend-ci"
---

# Elective: AI Hacking (Offensive AI Security Delta Sprint)

One job: deepen offensive AI red-teaming beyond the core pipeline by comparing all three open-source test layers and building a reusable personal red-team harness.

- **Cost & Hardware Badge:** **`$0`** within free Google AI Studio Gemini Flash API / local `Ollama` quotas (synthetic data only!).
- **Unlock Gate:** Complete **`04_threat-model`** (recommended: **`06_defend-ci`**) first so this runs as a sharp delta sprint instead of repeating core labs.
- **Duration:** ~35–45 h full draft; ~15–20 h delta when skipping core overlaps.

## Inputs
- Reference (every run): `../../STATUS.md`
- Reference (every run): `../../_shared/ROE.md`
- Working (optional, if built in core): `../../stages/04_threat-model/output/THREAT_MODEL.md`
- Source draft (only if needed): `../../_archive/shared-md-inputs/side-course-ai-hacking.md`

Do NOT load: Stages `00`–`02`, other electives, or `_archive/audit-report/`.

## Overlap Skip List & 2027 Fixes
- **SKIP if already completed in Core Stages `04`–`06`:** `PortSwigger` Apprentice server-side & Web LLM labs, `OWASP FinBot` base walkthrough, basic MCP poisoning labs, and first-time `Promptfoo` CI setup (~2/3 of the original draft overlaps core!).
- **2027 Taxonomy Upgrade:** Replace the draft's `OWASP LLM Top 10 (2025)` reference with **`OWASP Top 10 for Agentic Applications 2026 (ASI01–ASI10)`** (https://genai.owasp.org/top-10-for-agentic-applications-2026/) + **`OWASP LLM Top 10: 2026`** (https://genai.owasp.org/top-10-for-llm-applications-2026/).
- **`Hacker101` caveat:** Community reports note 26 CTF points do not automatically yield private bounty invites — invites often stall until valid public bugs are triaged. Treat bug bounty strictly as optional, published-scope-only.

## Process (Net-New Focus)
1. **Why LLMs fundamentally fail:** Watch Andrej Karpathy's 1-hr *Intro to LLMs* and write a crisp 5-line explanation of tokenization and why models cannot natively separate data from instructions.
2. **Three-Tool Layer Comparison** against your **own** synthetic agent or local lab target (never third-party endpoints!):
   - **`NVIDIA garak`** (https://github.com/NVIDIA/garak) — endpoint probe scanner
   - **`Promptfoo`** (https://github.com/promptfoo/promptfoo) — CI PR regression gate *(note: OpenAI acquisition announced Mar 2026)*
   - **`Microsoft PyRIT`** (https://github.com/microsoft/PyRIT) — adaptive multi-turn attacker-LLM orchestrator
   - *Optional independent / guardrail layer:* **UK AISI `Inspect AI` / `Inspect Cyber`** (https://inspect.aisi.org.uk/ · https://inspect.cyber.aisi.org.uk/), **Meta `PurpleLlama` / `LlamaFirewall`** (https://github.com/meta-llama/purplellama), and *Mindgard AI Security Labs* (browser companion — verify free limits logged in: https://mindgard.ai/).
   Record a table comparing what each tool catches, misses, cost/latency, vendor-neutrality, and CI fit.
3. **Reusable Personal Harness + Methodology:** Assemble a lightweight target-adapter harness (prompt library + scoring + report template) and a 1-page *"How I'd Red-Team Your Agent"* methodology pairing every attack step with its deterministic external defense.

## Outputs
- `red-team-trio-comparison.md` → `output/`
- `harness/` (no real API keys, synthetic targets only) → `output/`
- `methodology-one-pager.md` → `output/`
- `check.md` → `./check.md`

## Check
**AI-off ROE + completeness check:** Confirm `garak`, `Promptfoo`, and `PyRIT` are compared on distinct layers, zero unauthorized targets or live commercial payloads exist, and 2026 OWASP IDs (`ASI01`–`ASI10` + `LLM01`–`LLM10:2026`) are used. Write `pass` / `fail: <why>` in `check.md`, then **return to core**: clear `active_elective` and restore `paused_core_stage` in [STATUS.md](../../STATUS.md).
