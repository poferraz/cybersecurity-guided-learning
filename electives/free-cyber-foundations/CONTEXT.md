---
title: "free-cyber-foundations — Free Cybersecurity Foundations ($0)"
description: "CS50 Cyber, TCM SOC 101, and dual-chair incident lab ($0; VirtualBox needs desktop RAM)."
type: elective
elective: free-cyber-foundations
cost: "$0 (desktop RAM needed for local VirtualBox/AD)"
hardware_tier: "homelab-16gb"
lanes: "soc,red-team,grc"
unlock: "Before or within Core Stage 01_fit-gate / 02_foundations"
---

# Elective: Free Cybersecurity Foundations

One job: add defender-first intuition (CS50 + TCM `SOC 101`) and a dual-chair offensive/defensive incident write-up — without bloating the core pipeline.

- **Cost & Hardware Badge:** **`$0`** on YouTube/browser. Local VirtualBox / Active Directory labs require desktop RAM (not mobile/Chromebook friendly).
- **Unlock Gate:** Anytime before or right after `01_fit-gate`. Do **not** run simultaneously at full speed alongside the core track.
- **Duration:** ~6 weeks (~40–55 h total if run solo; shorter when skipping overlaps).

## Inputs
- Reference (every run): `../../STATUS.md`
- Reference (every run): `../../_shared/ROE.md`
- Source draft (only if needed): `../../_archive/shared-md-inputs/side-curriculum-free-cybersecurity-foundations.md`

Do NOT load: Stages `03`–`07`, other electives, or `_archive/audit-report/`.

## Overlap Skip List & 2027 Fixes
- **Replace paywalled `TryHackMe Cyber Security 101`** references in the original draft with **100% free `TryHackMe Pre Security`** (https://tryhackme.com/path/outline/presecurity).
- **Replace `LetsDefend`** (1 free lab hr/mo cap) with **`KC7 Cyber`** (https://kc7cyber.com/) or **`BTLO`** (https://blueteamlabs.online/).
- **Vintage warning:** Heath Adams' 15h *Full Ethical Hacking Course* dates to **July 2019** — treat it for **methodology and report writing**, not tool-version pinning.
- **Skip overlap:** If you already cleared `01_fit-gate`, skip duplicate `Pre Security` and introductory networking/Linux rooms.

## Process (Net-New Focus)
1. **Defender-first baseline:** Complete *Harvard CS50's Introduction to Cybersecurity* (~8h, freeCodeCamp YouTube: https://www.freecodecamp.org/news/learn-cybersecurity-from-harvard-university/) and audit your own devices/accounts (no secrets in Git!) into a **1-page Personal Security Baseline**.
2. **Offensive methodology + reporting (desktop only for VM labs):** Sample Heath Adams' *Full Ethical Hacking Course* (freeCodeCamp YouTube) focusing on enumeration flow and client-grade report structure.
3. **SOC fundamentals:** Complete *TCM Security `SOC 101`* (March 2025 free YouTube course, ~11h 51m): phishing header/MalDoc analysis, `tcpdump`/Wireshark, and `Snort` basics.
4. **Same Incident from Both Chairs:** On an authorized practice scenario (or sanitized sample PCAP/phishing email), write an offensive finding **side by side** with a defensive SOC incident ticket (what happened, evidence, verdict, escalation).

## Outputs
- `personal-security-baseline.md` (sanitized, no real IPs/emails/passwords) → `output/`
- `dual-chair-incident.md` → `output/`
- `check.md` → `./check.md`

## Check
Human self-check: explain hashing vs. encryption vs. encoding cold, confirm zero personal account details leaked into `personal-security-baseline.md`, and verify both offensive + defensive views exist for the same incident. Write `pass` / `fail: <why>` in `check.md`, then **return to core**: clear `active_elective` and restore `paused_core_stage` in [STATUS.md](../../STATUS.md).
