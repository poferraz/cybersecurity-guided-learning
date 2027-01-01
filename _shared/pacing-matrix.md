---
type: factory-reference
description: "Three-track pacing matrix (Fast 14w / Standard 24w / Slow 34w) and staggered Google Skills 35-credit/month budget."
---

# Pacing Matrix & Free-Quota Budget

All three core tracks cover the same 8 stages (`00`–`07`) at **$0 required cost** and decouple calendar weeks from folder numbering. Choose your track in [STATUS.md](../STATUS.md).

## 1. Track Comparison

| Track | Duration | Weekly Pace | Total Hours | Best Fit | Key Additions / Skips |
|---|---:|---:|---:|---|---|
| `fast-14w` | 14 wks | ~10 h/wk | ~140 h | Shipping devs (TS/Python) | TypeScript `@google/adk`, Bandit 27–32 Git, Docker `Juice Shop` |
| `standard-24w` | 24 wks | ~8 h/wk | ~192 h | General beginners | Full Cisco/Linux/HTTP/IAM + `Kaggle Python` (5h) bridge |
| `slow-34w` | 34 wks | ~6.5 h/wk | ~220 h | Zero-code beginners | Adds `Kaggle Intro to Programming` (5h), `picoCTF Webshell`, +1 buffer wk/heavy phase |

## 2. Hours per Core Stage (`stages/00`–`07`)

| Stage | Standard Wks (24w) | `standard-24w` | `fast-14w` | `slow-34w` | Primary Deliverable |
|---|---|---:|---:|---:|---|
| `00_setup` | Wk 1 | 8 h | 5 h | 10 h | Repo hygiene, ROE, LLM trust-boundary notes |
| `01_fit-gate` | Wks 2–4 | 24 h | 16 h | 28 h | LAN diagram, CLI playbook, **$0 Fit Gate** |
| `02_foundations` | Wks 5–8 | 32 h | 18 h | 42 h | Annotated Wireshark HTTPS (`#0`) + Flash CLI |
| `03_build-agent` | Wks 9–12 | 32 h | 22 h | 36 h | 3-tool ADK + MCP agent (`v1.0-baseline`) |
| `04_threat-model` | Wks 13–14 | 16 h | 12 h | 18 h | `THREAT_MODEL.md` (**Core `#1`**) |
| `05_attack-labs` | Wks 15–18 | 32 h | 26 h | 34 h | FinBot Agentic VAPT Report (**Core `#2`**) |
| `06_defend-ci` | Wks 19–22 | 32 h | 26 h | 34 h | `v2.0` + CI + Model Armor + KQL (**Core `#3`**) |
| `07_launch` | Wks 23–24 | 16 h | 15 h | 18 h | Lane capstone (**Core `#4`**) + portfolio polish |
| **Total** | **24 wks** | **192 h** | **140 h** | **220 h** | **4 core portfolio artefacts** |

## 3. `Google Skills` 35 Credits/Month Budget (Staggered)

Free Starter accounts grant **35 credits/month** (video courses cost 0 credits; live GCP labs consume credits and have **unpausable timers** — read the entire lab brief before clicking `Start Lab`).

| Calendar Month | Stage | Credit-Consuming Labs | Est. Credits |
|---|---|---|---:|
| Month 1 | `00_setup` | Intro GenAI & Intro LLMs (video courses) | 0 cr |
| Month 2 | `02_foundations` | 3 Cloud Security IAM / Service Account labs | ~8–10 cr |
| Month 3 | `03_build-agent` | Function Calling live GCP lab | ~10–12 cr |
| Month 5 | `06_defend-ci` | Model Armor + Sensitive Data Protection (3 labs) | ~14 cr |

> Verify exact sub-lab credit totals logged into `skills.google` before starting Month 5; local `Ollama` serves as a $0 fallback if you exhaust monthly credits.

## 4. Weekly Study Rhythm & Browser Fallbacks

- **Weekly loop:** Session A (*Learn* on Provider 1) → Session B (*Practise/Break* on Provider 2) → Session C (*Ship* proof to Git).
- **No-local-Docker fallback:** Hosted `OWASP FinBot CTF` + `picoCTF Webshell` + `KC7 Cyber` + `SadServers` + `pwn.college` run in any browser; local Docker (`FinBot ACS` / `Juice Shop` / `crAPI` / `DVMCP`) needs ~6–8 GB RAM.
- **Volatile free-tier API caveat:** Google AI Studio removed Gemini Pro models from the free API tier (Apr 2026) and deprecated `gemini-2.5-pro` (Dec 2026, routing to `gemini-3.8-flash`). Always verify current Flash/Flash-Lite quotas live at https://aistudio.google.com/docs/rate-limits rather than relying on cached daily limits — and keep local `Ollama` ready as an offline fallback.
- **Public library note:** Check your local library (e.g., Vancouver Public Library `vpl.ca`, verify logged-in 2027 access) for free `LinkedIn Learning` or `Gale Presents: Udemy` supplements before paying for courses.
