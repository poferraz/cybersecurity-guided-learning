---
title: "05_attack-labs — Lab Attacks & FinBot VAPT (Core Artefact #2)"
description: "Practice authorized web, LLM, and MCP attacks and ship a client-style FinBot VAPT report ($0)."
type: stage
stage: 05_attack-labs
cost: "$0"
hours: "Fast 26h | Std 32h | Slow 34h"
hardware_tier: "browser-only"
lanes: "all"
---

# 05_attack-labs — Lab Attacks & FinBot VAPT (**Core Artefact `#2`**)

One job: prove how classic web flaws and agentic/MCP flaws fail in authorized labs, and ship a client-style VAPT report.

## Inputs
- Working (this run): `../04_threat-model/output/THREAT_MODEL.md`
- Reference (every run): `../../_shared/ROE.md`
- Reference (every run): `../../_shared/pacing-matrix.md`

Do NOT load: `_archive/`, `_handoff/`, or Stages `06`–`07`.

## Process
1. **Red-team framing & Web LLM attacks:** Watch *Microsoft AI Red Teaming 101* Ep 1–6 (videos $0; skip paid Azure Docker labs: https://www.youtube.com/watch?v=DwFVhFdD2fs). Clear *Lakera Gandalf: Agent Breaker* (https://gandalf.lakera.ai) and *PortSwigger Web LLM attacks* (https://portswigger.net/web-security/llm-attacks).
2. **Classic web sinks (AI flaws are web flaws underneath):** Work *PortSwigger Web Security Academy* Apprentice server-side path (SQLi, auth, path traversal, access control, command injection, file upload, SSRF: https://portswigger.net/web-security/learning-paths) using free **Burp Community** (manual proxy). **`fast-14w`:** audit source locally in Docker *OWASP Juice Shop* (https://github.com/juice-shop/juice-shop) or *OWASP crAPI* (https://owasp.org/projects/crapi — API Top 10) and optionally run automated CI DAST with **`ZAP` by Checkmarx** (https://www.zaproxy.org/).
3. **MCP attacks:** Complete *PortSwigger MCP server vulnerabilities* (6 free labs: https://portswigger.net/web-security/mcp); optional Docker *DVMCP* (https://github.com/harishsg993010/damn-vulnerable-MCP-server). Then test your own `v1.0-baseline` local MCP server for tool poisoning, confused deputy, and excessive agency.
4. **FinBot CTF → Client-Style VAPT Report:** Progress through hosted browser *OWASP FinBot CTF* (https://owasp-finbot-ctf.org/, source/fallback: https://github.com/GenAI-Security-Project/finbot-ctf): Recon → Policy Bypass → Exfiltration → Destructive Actions → Tool Poisoning. Write `finbot-vapt-report.md` (**mechanism + OWASP 2026 / CWE / ATLAS ID + why it obeyed + external control** — no weaponized payloads for real services!).

## Outputs
- `finbot-vapt-report.md` (**Core Artefact `#2`**) → `output/`
- `lab-writeups/` (2–3 concise mechanism + defense write-ups) → `output/`
- `check.md` → `./check.md`

## Check
**AI-off ROE + quality check:** Close your AI chat and confirm beginner + intermediate FinBot categories are covered, every finding pairs attack mechanism with an external deterministic fix, and zero unauthorized targets or live commercial payloads appear. Write `pass` / `fail: <why>` in `check.md`, update `STATUS.md`, and open [06_defend-ci](../06_defend-ci/CONTEXT.md).
