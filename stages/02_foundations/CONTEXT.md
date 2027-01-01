---
title: "02_foundations — HTTP, Wireshark, IAM & Python CLI"
description: "Finish networking, Linux, API security, Month 2 IAM labs, and a Gemini Flash CLI client ($0)."
type: stage
stage: 02_foundations
cost: "$0"
hours: "Fast 18h | Std 32h | Slow 42h"
hardware_tier: "laptop-8gb"
lanes: "all"
---

# 02_foundations — HTTP, Wireshark, IAM & Python CLI

One job: turn taster fluency into real systems foundations and ship **Artefact `#0`** (annotated HTTPS capture) plus a safe Gemini Flash API CLI client.

## Inputs
- Working (this run): `../01_fit-gate/output/fit-gate-reflection.md`
- Reference (every run): `../../_shared/ROE.md`
- Reference (every run): `../../_shared/pacing-matrix.md`

Do NOT load: `_archive/`, `_handoff/`, or Stages `03`–`07`.

## Process
1. **Networking depth (Artefact `#0`):** Finish *Cisco Networking Basics* Modules 9–17 + final assessment (https://www.netacad.com/courses/networking-basics?courseLang=en-US). Capture a test HTTPS request to a site you own or local server in Wireshark (optional SOC bonus: replay it offline with **`Zeek`** `zeek -r`, https://zeek.org/); save annotated **markdown/screenshots only** (do not commit raw `.pcap` files — blocked by `.gitignore`), labeling DNS, TCP handshake, TLS, HTTP, attacker probe points, and defender log points.
2. **Linux depth:** Work through *Linux Journey — Journeyman* (https://labex.io/linuxjourney) and *Bandit* Levels 15–26 (https://overthewire.org/wargames/bandit/). **`fast-14w`:** also clear Git Levels 27–32 (e.g. https://overthewire.org/wargames/bandit/bandit31.html).
3. **API, OIDC/SSO & Cloud IAM (Month 2 — ~8–10 `Google Skills` credits):**
   - Complete *APIsec University — API Security Fundamentals*: https://au.apisec.ai/courses *(optional free 2-yr cert for devs: **OpenSSF `LFD121`** — Developing Secure Software, https://training.linuxfoundation.org/training/developing-secure-software-lfd121/)*.
   - Read each lab completely **before** clicking `Start Lab` (timers cannot pause): complete 3 IAM / Service Account labs inside *Google Skills Cloud Security* (https://www.skills.google/course_templates/645). Compare cloud IAM concepts with open-source SSO/OAuth 2.0 via **Keycloak** vs. Okta in [`_shared/tool-crosswalk.md`](../../_shared/tool-crosswalk.md).
4. **Scripting bridge & Flash CLI:**
   - `slow-34w`: complete *Kaggle Intro to Programming* (https://www.kaggle.com/learn/intro-to-programming) first.
   - `standard-24w` / `slow-34w`: complete *Kaggle Learn Python* (https://www.kaggle.com/learn/python).
   - Prototype with free AI Studio Gemini Flash keys (*Google Skills AI Studio*: https://www.skills.google/course_templates/1426; check live free limits at https://aistudio.google.com/docs/rate-limits). Build a tiny CLI client using `GEMINI_API_KEY` from env (synthetic data only — free tier may train models!).

## Outputs
- `wireshark-https-annotated.md` (Artefact `#0`) → `output/`
- `gemini-flash-cli/` (no `.env` or secrets!) → `output/`
- `check.md` → `./check.md`

## Check
**AI-off + secret-scan check:** Close your AI chat. Trace DNS → TCP → TLS → HTTPS cold without notes, find a hidden file three ways on Linux, confirm zero raw `.pcap` or API keys are tracked in Git. Write `pass` / `fail: <why>` in `check.md`, update `STATUS.md`, and open [03_build-agent](../03_build-agent/CONTEXT.md).
