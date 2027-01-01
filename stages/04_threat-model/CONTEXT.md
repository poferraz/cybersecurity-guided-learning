---
title: "04_threat-model — Threat Modeling (Core Artefact #1)"
description: "Map your v1.0 agent against OWASP Agentic & LLM 2026, MITRE ATLAS, and NIST AI 600-1 ($0)."
type: stage
stage: 04_threat-model
cost: "$0"
hours: "Fast 12h | Std 16h | Slow 18h"
hardware_tier: "browser-only"
lanes: "all"
---

# 04_threat-model — Threat Modeling (**Core Artefact `#1`**)

One job: write an auditable `THREAT_MODEL.md` for your `v1.0-baseline` agent using **2026/2027 taxonomies** before attacking anything.

## Inputs
- Working (this run): `../03_build-agent/output/architecture-trust-boundaries.md`
- Reference (every run): `../../_shared/ROE.md`
- Reference (every run): `../../_shared/pacing-matrix.md`

Do NOT load: `_archive/`, `_handoff/`, or Stages `05`–`07` *(optional elective detour after this stage: `ai-hacking`)*.

## Process
1. **Baseline AI security theory:** Complete *Microsoft Learn — AI Security Fundamentals* (all 3 modules, ~2h 10m): https://learn.microsoft.com/en-us/training/paths/ai-security-fundamentals
2. **2026 Taxonomies (do NOT use standalone 2025 list):**
   - *OWASP Top 10 for Agentic Applications 2026 (`ASI01`–`ASI10`)*: https://genai.owasp.org/top-10-for-agentic-applications-2026/
   - *OWASP Top 10 for LLM Applications 2026 (`LLM01`–`LLM10`, Aug 3, 2026 — first edition backed by 6,639 real incidents)*: https://genai.owasp.org/top-10-for-llm-applications-2026/  
     `LLM01` Prompt Injection · `LLM02` Sensitive Info Disclosure · **`LLM03` Excessive Agency** *(↑ #6→#3)* · `LLM04` Supply Chain · `LLM05` Data & Model Poisoning · **`LLM06` Unbounded Consumption** *(↑ #10→#6)* · `LLM07` Misinformation · **`LLM08` Hidden Context Exposure** *(renamed from System Prompt Leakage)* · `LLM09` Vector & Embedding Weaknesses · `LLM10` Improper Output Handling.
   - Read 5 real case studies on *MITRE ATLAS*: https://atlas.mitre.org/
   - Vocabulary anchor: *NIST AI 100-2 E2025* (Adversarial ML taxonomy: https://csrc.nist.gov/pubs/ai/100/2/e2025/final; watch Nov 2026 draft *SP 2400-102e2026*: https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd).
3. **Controls, verification & governance references:**
   - *OWASP AI Exchange* general controls: https://owaspai.org/docs/1_general_controls/
   - *OWASP AISVS* (testable AI requirements): https://owasp.org/projects/artificial-intelligence-security-verification-standard-aisvs-docs · *OWASP ASVS 5.0* (web/AppSec baseline): https://github.com/OWASP/ASVS · *OWASP AIVSS* (severity scoring): https://aivss.owasp.org/
   - *CoSAI Risk Map* (OASIS Open, incl. donated *Google SAIF* data): https://www.coalitionforsecureai.org/ and https://saif.google/ · *NIST AI RMF / AI 600-1*: https://assurecore.net/resources/frameworks/nist_ai_rmf
4. **Author `THREAT_MODEL.md`:** For every `ASI01`–`ASI10` and `LLM01`–`LLM10:2026` item, record: *(a)* applies to `v1.0`?, *(b)* concrete attack path, *(c)* impact, *(d)* external deterministic control (outside the model!), *(e)* detection/log signal.

## Outputs
- `THREAT_MODEL.md` (**Core Artefact `#1`**) → `output/`
- `check.md` → `./check.md`

## Check
**AI-off timed check:** Close your AI chat. Pick any unfamiliar AI feature idea and threat-model it in 20 minutes without notes using `ASI01`–`ASI10` + `LLM01`–`LLM10:2026` — naming controls *outside* the system prompt. Write `pass` / `fail: <why>` in `check.md`, update `STATUS.md`, and open [05_attack-labs](../05_attack-labs/CONTEXT.md).
