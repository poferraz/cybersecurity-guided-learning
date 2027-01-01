<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
    <img alt="Cybersecurity Guided Learning — Free, Forkable AI + Cybersecurity Curriculum" src="assets/banner-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/poferraz/cybersecurity-guided-learning/actions/workflows/ci.yml"><img src="https://github.com/poferraz/cybersecurity-guided-learning/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/poferraz/cybersecurity-guided-learning/actions/workflows/link-check.yml"><img src="https://github.com/poferraz/cybersecurity-guided-learning/actions/workflows/link-check.yml/badge.svg" alt="Link Health Check"></a>
  <a href="https://securityscorecards.dev/viewer/?uri=github.com/poferraz/cybersecurity-guided-learning"><img src="https://api.securityscorecards.dev/projects/github.com/poferraz/cybersecurity-guided-learning/badge" alt="OpenSSF Scorecard"></a>
  <img src="https://img.shields.io/badge/core_cost-%240-000000.svg" alt="Core Cost $0">
  <a href="LICENSE"><img src="https://img.shields.io/badge/code-MIT-000000.svg" alt="MIT License for code"></a>
  <img src="https://img.shields.io/badge/prose-CC%20BY%204.0-525252.svg" alt="CC BY 4.0 for curriculum prose">
</p>

**Cybersecurity Guided Learning** is a free, forkable **AI + cybersecurity curriculum** built for real beginners — no CS degree, no paid subscriptions, and no guesswork. Learn the few fundamentals that actually matter by **building something small, breaking it in a safe legal lab, fixing it with real controls, and keeping proof you can show.**

---

## Why This Exists (Made for Humans, Not Link Dumps)

Most "free cybersecurity roadmaps" hide paywalls halfway through, drown beginners in 200 links, or ask an AI to spit out answers so nothing sticks. This repo does the opposite:

- **Actually `$0` through the core:** Every required room, course, tool, and API step in Stages `00`–`07` is free (verified Jan 2027). Paid labs and optional cloud bills live behind bold warning gates in `electives/`.
- **Stop anytime with zero sunk cost:** Stage `01` is a 3-week fit gate — sample networking, Linux, offense, and defense first. If it doesn't click, you stop having spent `$0`.
- **AI helps you think, never spoils the lab:** An optional tutoring skill (`.agents/skills/guided-learning-tutor/SKILL.md`) applies Google's 5 official LearnLM principles — hints first, one concept at a time, and recall checks so knowledge sticks.
- **Readable on your phone or in an AI agent:** Plain Markdown files hold your exact next step ([STATUS.md](STATUS.md)), built on the **Interpretable Context Methodology** (`RinDig/icm-architect` Hybrid Umbrella).

---

## Pick Your Free Track (`$0` Required Core)

All three tracks complete the same 8 core stages (`00`–`07`) and ship **4 real portfolio artefacts** — pick the pace that fits your life:

| Track | Duration | Weekly Pace | Total | Best Fit |
|---|---:|---:|---:|---|
| `fast-14w` | 14 wks | ~10 h/wk | ~140 h | Already comfortable shipping code (TypeScript / Python) |
| `standard-24w` | 24 wks | ~8 h/wk | ~192 h | General beginners (full networking, Linux, IAM, Python bridges) |
| `slow-34w` | 34 wks | ~6.5 h/wk | ~220 h | Complete zero-code beginners (adds programming intro + buffer weeks) |

Full stage-by-stage hours, browser fallbacks, and staggered free `Google Skills` credit budget: [_shared/pacing-matrix.md](_shared/pacing-matrix.md).

---

## Start in 3 Easy Steps

1. **Fork this repo and create your own branch** *(keeps `main` clean at Week 0 so your progress stays readable on GitHub mobile)*:
   ```bash
   git checkout -b my-run
   ```
2. **Pick your track in [STATUS.md](STATUS.md)** (`fast-14w` | `standard-24w` | `slow-34w`).
3. **Open [stages/00_setup/CONTEXT.md](stages/00_setup/CONTEXT.md)** and follow `Inputs → Process → Outputs → Check`. Copy [_shared/templates/study-log.md](_shared/templates/study-log.md) into `study-logs/` each week.

> **Prefer browsing visually?** Enable **Settings → Pages → Source: GitHub Actions** on your fork to publish the interactive `$0` explorer (`docs/index.html`) — featuring `Track × Hardware × Lane` filters, a 20-row Tool Crosswalk, an AI-Off Check Timer, and a `STATUS.md` exporter (deployed by SHA-pinned `.github/workflows/pages.yml`).

---

## What You'll Build & Learn (At a Glance)

| Stage | Focus | What You Walk Away With |
|---|---|---|
| [00_setup](stages/00_setup/CONTEXT.md) | Tooling, secret hygiene, ROE, AI fluency | Safe GitHub repo + LLM trust-boundary notes |
| [01_fit-gate](stages/01_fit-gate/CONTEXT.md) | Networking, Linux CLI, security basics | Redacted LAN map, CLI notebook, **$0 Fit Gate** |
| [02_foundations](stages/02_foundations/CONTEXT.md) | HTTP, Wireshark, Cloud IAM, Python CLI | Annotated HTTPS capture (`#0`) + Gemini Flash CLI |
| [03_build-agent](stages/03_build-agent/CONTEXT.md) | `Google ADK` v2.0, local MCP, untrusted RAG | 3-tool baseline agent (`v1.0-baseline`) |
| [04_threat-model](stages/04_threat-model/CONTEXT.md) | OWASP Agentic & LLM 2026, `MITRE ATLAS` | **`THREAT_MODEL.md` (Core `#1`)** |
| [05_attack-labs](stages/05_attack-labs/CONTEXT.md) | PortSwigger Web/LLM/MCP, `OWASP FinBot CTF` | **Client-style FinBot VAPT Report (Core `#2`)** |
| [06_defend-ci](stages/06_defend-ci/CONTEXT.md) | Hardening, `Model Armor`, `Promptfoo`/`garak`, `KC7` KQL | **`v2.0` + CI red-team + SIEM rules (Core `#3`)** |
| [07_launch](stages/07_launch/CONTEXT.md) | Pick 1 lane (AppSec / Red Team / SOC / GRC) | **Lane capstone (Core `#4`)** + portfolio & cert check |

---

## Optional Side Branches ([electives/](electives/_index.md))

Pause any core stage (using `paused_core_stage` in [STATUS.md](STATUS.md)) when you want extra depth — each branch carries an unlock gate, overlap skip list, and honest cost/hardware badge:

- **[free-cyber-foundations](electives/free-cyber-foundations/CONTEXT.md)** — Harvard CS50 Cyber, TCM `SOC 101`, dual-chair incident ticket (`$0`; local VirtualBox/AD needs desktop RAM).
- **[ai-hacking](electives/ai-hacking/CONTEXT.md)** — Karpathy *Intro to LLMs*, `garak` vs. `Promptfoo` vs. `PyRIT` comparison, reusable red-team harness (`$0`).
- **[blue-team-homelab](electives/blue-team-homelab/CONTEXT.md)** — Self-hosted SOC, DFIR & RE lab: `Wazuh 5.0`, `Velociraptor`, `Zeek 9.0`, `Prowler 5`, `Shuffle`, `OpenCTI`/`MISP`, `Ghidra`/`OST2` (`$0` OSS; `16–32 GB` desktop RAM).
- **[clouds-against-humanity](electives/clouds-against-humanity/CONTEXT.md)** — `OpenTofu`, `Spacelift`, `Doppler`, `Twingate` Zero-Trust lab (**`$0` Stage 0 · `~$12/mo` Stage 1 + teardown gate**).

---

## Quick Map & Safety

- **Your next step (mobile-friendly):** [STATUS.md](STATUS.md) · **Full map:** [CONTEXT.md](CONTEXT.md) · **Agent router:** [AGENTS.md](AGENTS.md)
- **Safety & ethics:** [_shared/ROE.md](_shared/ROE.md) *(authorized practice labs only; never paste real secrets or PII into free AI APIs)*
- **Tool crosswalk (20 tools):** [_shared/tool-crosswalk.md](_shared/tool-crosswalk.md) · **Git hygiene:** [_shared/git-hygiene-checklist.md](_shared/git-hygiene-checklist.md)
- **LearnLM Tutor in Antigravity:** `.agents/skills/guided-learning-tutor/SKILL.md` *(if you only want to study without editing the curriculum architecture, remove or disable `.agents/GEMINI.md`)*
- **Provenance vaults:** `_archive/` and `_handoff/` preserve the read-only Jan 2027 audit, 260-URL bibliography, and source drafts (skipped during normal study loads).

### Local Checks (Python 3 stdlib only — zero installs)

```bash
python3 -I _tools/links.py        # verify every relative link and stage input resolves
python3 -I _tools/build_site.py   # rebuild static GitHub Pages explorer → docs/index.html
```

---

## Help Improve This Curriculum

Spotted a paywall, broken link, or confusing step? You don't need to write code to help — open an issue via `.github/ISSUE_TEMPLATE/` or read [CONTRIBUTING.md](CONTRIBUTING.md). Security reports go privately via [SECURITY.md](SECURITY.md). Please follow our [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License & Attribution

- **Original starter code & tooling:** [MIT License](LICENSE) (`Copyright © 2027 Paulo Ferraz`).
- **Original curriculum prose:** **CC BY 4.0** (free to share and adapt with attribution).
- **Upstream resources** keep their own licenses — notably `Linux Journey` (`CC BY-SA 4.0`) and `Anthropic AI Fluency` (`CC BY-NC-SA 4.0`).
