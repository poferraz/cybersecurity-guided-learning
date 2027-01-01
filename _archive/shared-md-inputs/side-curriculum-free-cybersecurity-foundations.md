# Side Curriculum: Free Cybersecurity Foundations ($0 Track)

Companion to `break-into-ai-cybersecurity-complete-course.md`. Source inspiration: @getuacademy's "Cost of learning cybersecurity in 2027" reel (2026-12-16) — four free resources, rebuilt here into a sequenced curriculum with honest caveats.

**Who it's for:** absolute beginners who want a no-cost on-ramp before/within main-course Phases 1–2, or learners deciding offensive vs defensive.
**Length:** 6 weeks, 6–9 hrs/week (~40–55 hrs including lab time). Video alone is ~35 hrs; watching is not learning — every week pairs video with doing.
**Honest caveat:** "free" needs an asterisk. TryHackMe's best paths sit behind a subscription; free rooms exist but are a sampler. Everything else below is genuinely $0 on YouTube. Free resources teach skills; they do not by themselves get anyone hired — portfolio + proof does that (main course Phase 7).

## The four resources, identified and rated

1. **Harvard CS50's Introduction to Cybersecurity** (David Malan, via freeCodeCamp YouTube, ~8 hrs) — 9/10. Securing accounts, data, systems, software, privacy; security as trade-offs. Best conceptual foundation on this list.
   https://www.freecodecamp.org/news/learn-cybersecurity-from-harvard-university/
2. **Full Ethical Hacking Course: Network Penetration Testing** (Heath Adams / TCM Security, via freeCodeCamp YouTube, ~15 hrs) — 8.5/10. Lab setup, Linux/Python basics, Nmap, exploitation, Active Directory attacks, report writing. Recorded years ago; tool versions date, methodology doesn't.
3. **TryHackMe** (browser labs) — 8/10 with asterisk. Hands-on machines/rooms in the browser; free tier is a taster, subscription unlocks the full paths. Already core in the main course.
   https://tryhackme.com/path/outline/cybersecurity101
4. **TCM Security SOC 101** (YouTube, ~12 hrs) — 8.5/10. SOC concepts, phishing analysis, tcpdump/Wireshark/Snort, endpoint security, home SOC lab. The defensive counterweight most free lists lack.

## Sequence

### Weeks 1–2 — Think like a defender first (CS50 Cybersecurity)
- Securing accounts (passwords, MFA, passkeys) → data (hashing, encryption, backups) → systems → software → privacy
- Do: audit your own accounts/devices against each section; fix what you find. Write a one-page personal security baseline.
- Checkpoint: explain hashing vs encryption vs encoding, and why MFA beats password complexity, without notes.

### Weeks 3–4 — Offensive method (TCM Ethical Hacking, first half + TryHackMe)
- Build the virtual lab; Linux and Python-for-hackers basics; networking refresher; Nmap scanning/enumeration
- Pair every video block with a TryHackMe room on the same topic (Network Fundamentals, How The Web Works, Nmap room)
- Rule zero: lab machines and authorised platforms only, never real networks without written permission.
- Checkpoint: enumerate and exploit a practice machine end-to-end and write it up like a pentest report section.

### Week 5 — Active Directory + reporting (TCM, second half)
- AD attack paths, lateral movement, privilege escalation — and the mitigations for each
- Report writing and career section: clients pay for the report, not the shell
- Checkpoint: one full mock report (finding, impact, evidence, remediation) from your Week 3–5 lab work.

### Week 6 — Defensive operations (TCM SOC 101)
- SOC workflow, alert triage, phishing analysis, Wireshark/tcpdump packet analysis, Snort basics, endpoint telemetry
- Do: analyse a sample pcap and a phishing email; write an incident ticket (what happened, evidence, verdict, escalation)
- Checkpoint: offensive report + defensive ticket side by side — same incident from both chairs if you can manage it.

## Decision gate (end of Week 6)
- Loved breaking in → main course offensive lane (PortSwigger, FinBot, AI Hacking side course)
- Loved investigating → defensive lane (LetsDefend, CyberDefenders, SOC path)
- Loved building/securing systems → AppSec/AI security lane (main course Phases 3–6)
- Loved none of it → stop here, $0 spent, question answered. Valid outcome.

## How it plugs into the main course
- Replaces/extends the Phase 1 taster for learners who want more depth before committing, and front-loads CS50 concepts that make Cisco networking and Bandit click faster.
- SOC 101 is the on-ramp to the Phase 6–7 defensive work; TCM AD content feeds Phase 2 Windows/AD rooms.
- Do not run this AND the full main course at full speed simultaneously — it's a side track, not a second job.
