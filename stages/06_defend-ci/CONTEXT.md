---
title: "06_defend-ci — Hardened v2.0, CI Red-Team & KQL (Core Artefact #3)"
description: "Harden v2.0 agent, benchmark Model Armor, wire Promptfoo/garak CI, and hunt logs in KC7 ($0, Month 5)."
type: stage
stage: 06_defend-ci
cost: "$0"
hours: "Fast 26h | Std 32h | Slow 34h"
hardware_tier: "laptop-8gb"
lanes: "all"
---

# 06_defend-ci — Hardened `v2.0`, CI Red-Team & KQL (**Core Artefact `#3`**)

One job: ship the centrepiece portfolio repo where attacks that succeeded on `v1.0` deterministically fail in CI on `v2.0`, backed by SIEM detection rules.

## Inputs
- Working (this run): `../05_attack-labs/output/finbot-vapt-report.md`
- Reference (every run): `../../_shared/ROE.md`
- Reference (every run): `../../_shared/pacing-matrix.md`

Do NOT load: `_archive/`, `_handoff/`, or Stage `07`.

## Process
1. **Refactor `v2.0-hardened`:** Walk *OWASP FinBot Guided ACS Defense Lab* (https://owasp-genai-acs.org/docs/labs/finbot/; Docker ~6–8 GB RAM, or study concepts + apply directly if browser-only). Rebuild your Stage `03` agent with: token-bound MCP identity, Pydantic/Zod strict schemas, ADK human-in-the-loop approval callbacks, RAG data delimiters, and loop/token kill switch.
2. **Custom Code vs. Managed Guardrail (Month 5 — ~14 `Google Skills` credits):** Take *Model Armor* video course (0 cr, https://www.skills.google/course_templates/1385). Read briefs before clicking unpausable lab timers: *Active Shielding* (https://www.skills.google/focuses/164909?parent=catalog), *Sanitize w/ Model Armor* (https://www.skills.google/focuses/167199?parent=catalog), and *Protect AI Workloads* (https://www.skills.google/course_templates/1889). Verify sub-lab credit totals logged in! Record a **Custom Code vs. Model Armor catch/miss matrix** (note single-turn / encoding bypass limits).
3. **Automated CI Red-Teaming & Supply-Chain Integrity:**
   - Review *OpenAI Academy — Evaluate AI Applications* (https://help.openai.com/en/articles/20001270-openai-academy-courses). Wire **`Promptfoo`** (`promptfoo eval --no-share --fail-on-error`, https://github.com/promptfoo/promptfoo, OWASP agentic docs: https://www.promptfoo.dev/docs/red-team/owasp-agentic-ai/) and **`NVIDIA garak`** baseline probe (https://github.com/NVIDIA/garak) into GitHub Actions CI.
   - **Vendor-neutrality note:** OpenAI announced its acquisition of Promptfoo on March 9, 2026 (https://openai.com/index/openai-to-acquire-promptfoo/). Keep your eval suite portable by reviewing **UK AISI `Inspect AI` / `Inspect Cyber`** (https://inspect.aisi.org.uk/ and https://inspect.cyber.aisi.org.uk/) — independent, model-agnostic Python evals.
   - **Supply-chain CI defense (mandatory 20-min postmortem):** Read the March 2026 **TeamPCP (`CVE-2026-33634`)** Trivy → `LiteLLM` PyPI compromise ([AV26-283](https://www.cyber.gc.ca/en/alerts-advisories/aqua-security-security-advisory-av26-283), [GHSA-69fq-xp46-6x23](https://github.com/advisories/GHSA-69fq-xp46-6x23)). Pin **all** GitHub Actions in your workflow to immutable 40-char commit SHAs (never bare `@vX` tags) and set `permissions: contents: read`. Optional free badges from **OpenSSF Education** (https://openssf.org/training/): `LFD126` (*Finding & Fixing Vulns Using AI*), `LFEL1006` (*Scorecard*), or `LFS182` (*Sigstore*).
4. **Defensive SOC / KQL hunting (replaces `LetsDefend` 1h/mo cap — new content moved to HTB Oct 2026):** Complete *KC7 Cyber* `KQL 101` (https://kc7cyber.com/module/kql-101-an-introduction-to-kusto-query-language) + 1 investigation (`A Rap Beef` at https://kc7cyber.com/) and 1 *CyberDefenders* (https://cyberdefenders.org/blue-team-labs/) or *BTLO* (https://blueteamlabs.online/) DFIR case. Write **3 KQL/Sigma detection rules** over your `v2.0` agent logs.

## Outputs
- `agent-v2/` (tagged `v2.0-hardened` + SHA-pinned GitHub Actions CI + before/after table + residual risk note) → `output/`
- `model-armor-comparison.md` → `output/`
- `detections/` (3 KQL/Sigma rules + 1 DFIR incident report) → `output/`
- `check.md` → `./check.md`

## Check
**Reproducibility + AI-off check:** A stranger (or CI run) can execute the `Promptfoo` suite against `v1.0` vs. `v2.0` and observe failing attacks blocked on `v2.0`, every third-party Action in `.github/workflows/` is SHA-pinned with zero committed secrets, and you can explain cold why mutable tags failed in `CVE-2026-33634`. Write `pass` / `fail: <why>` in `check.md`, update `STATUS.md`, and open [07_launch](../07_launch/CONTEXT.md).
