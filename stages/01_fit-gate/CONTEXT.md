---
title: "01_fit-gate — 3-Week Cyber Fit Gate"
description: "Sample networking, Linux CLI, and offensive/defensive basics at $0 before committing deeper."
type: stage
stage: 01_fit-gate
cost: "$0"
hours: "Fast 16h | Std 24h | Slow 28h"
hardware_tier: "browser-only"
lanes: "all"
---

# 01_fit-gate — 3-Week Cyber Fit Gate

One job: test which cybersecurity slice pulls hardest (networking, Linux, offense, defense, or AI) at **$0 spent**.

## Inputs
- Working (this run): `../00_setup/output/week01-llm-trust-boundaries.md`
- Reference (every run): `../../_shared/ROE.md`
- Reference (every run): `../../_shared/pacing-matrix.md`

Do NOT load: `_archive/`, `_handoff/`, Stages `02`–`07`, or `electives/` *(optional detour note: `free-cyber-foundations` exists if you want CS50 Cyber before committing)*.

## Process
1. **Networking sample:** Complete *Cisco Networking Basics* Modules 1–8 (https://www.netacad.com/courses/networking-basics?courseLang=en-US); optional explainer fallback: *Practical Networking* Module 1 (https://www.practicalnetworking.net/index/networking-fundamentals-how-data-moves-through-the-internet/). Draw a **redacted** home LAN diagram (no real public IPs/MACs/SSIDs).
2. **Linux CLI puzzles:** Pair *Linux Journey — Grasshopper* (https://labex.io/linuxjourney) with *OverTheWire Bandit* Levels 0–15 (https://overthewire.org/wargames/bandit/). Browser shell fallbacks for Chromebooks/locked-down machines: *picoCTF Webshell* (https://webshell.picoctf.org/), *`pwn.college`* (https://pwn.college/), or *SadServers* (https://sadservers.com/) for live Linux debugging. Log commands you learned (never commit Bandit passwords!).
3. **Security both sides (100% free swap for half-paywalled CS101):** Complete *TryHackMe Pre Security* Sections 1, 3, and 6 (https://tryhackme.com/path/outline/presecurity).
4. Write `fit-gate-reflection.md`: what made you lose track of time, which lane feels natural, and whether to continue or stop cleanly at `$0`.

## Outputs
- `lan-diagram-redacted.md` (or image) → `output/`
- `linux-cli-playbook.md` → `output/`
- `fit-gate-reflection.md` → `output/`
- `check.md` → `./check.md`

## Check
**$0 Fit Gate (human check):** confirm zero passwords/Bandit flags are in `output/`, and record `continue -> <preferred lane>` or `stop at $0` in `fit-gate-reflection.md`. Line 1 of `check.md` = `pass` or `fail: <why>`. If continuing, update `STATUS.md` and open [02_foundations](../02_foundations/CONTEXT.md).
