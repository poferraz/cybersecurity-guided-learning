# External Electives Reference & Live Audit: `Clouds-Against-Humanity` + Side Courses

## 1. `ChiefGyk3D/Clouds-Against-Humanity`
- **Repository URL:** https://github.com/ChiefGyk3D/Clouds-Against-Humanity (Apache-2.0 License; launched Oct 10, 2026; wiki mirrored in `docs/wiki/` and cost gates in `docs/cost.md`)
- **Architecture & Pedagogical Value:**
  - Builds a locked-down DigitalOcean cloud environment provisioned with **`OpenTofu`** (IaC), applied via **`Spacelift`** (GitOps CI/CD), injected with secrets by **`Doppler`**, and reachable exclusively over **`Twingate`** Zero-Trust Network Access (**zero open public inbound ports, no public SSH, no bastion host, no traditional VPN**).
  - Includes **`OWASP Threat Dragon`** threat modeling, cloud billing budget alerts, date-stamped pricing tables, and explicit *"decisions that were wrong the first time"* (`Lessons learned`) failure logs.
- **Prerequisites & Cost Boundaries for Elective Contract:**
  - **Assumed Baseline:** Power-user / IT help-desk / CompTIA A+-equivalent comfort with computers, routers, and basic networking (unlocks cleanly after Core Stage 02 Cloud IAM or post-Stage 06 as a DevSecOps extension).
  - **Billing Boundary:** Reading `docs/wiki/`, `OWASP Threat Dragon`, mock-provider IaC checks, and **Stage 0** (VPC + default-deny firewall) cost **$0**; **Stage 1** (two DigitalOcean droplets + Twingate connector) introduces **~$12/month** on DigitalOcean (or ~$13–$34/mo on GCP once trial credits expire) and requires strict `tofu destroy` teardown verification to avoid orphaned charges.

---

## 2. Side Course: AI Hacking (`_archive/shared-md-inputs/side-course-ai-hacking.md`)
- **Origin:** Rebuilt from `@hackedbyilan`'s 7-step AI hacking roadmap (Dec 23, 2026); 6 weeks, ~35–45h, $0-first.
- **Net-New High-Value Material to Keep in Elective:**
  - **Andrej Karpathy's 1-hr `Intro to LLMs`** (tokenization and why models cannot natively separate data from instructions).
  - **Three-Layer Red-Team Tool Comparison:** `NVIDIA garak` (endpoint probe scanner) vs. `Promptfoo` (CI PR regression gate) vs. `Microsoft PyRIT` (adaptive multi-turn attacker-LLM orchestrator).
  - **Week 6 Personal Reusable AI Red-Team Harness** + 1-page *"How I'd Red-Team Your Agent"* methodology.
- **Overlap & 2027 Fixes Required in Elective Contract:**
  - Roughly two-thirds of Weeks 1, 3, 4, and 5 overlap Core Stages 04–06 (`PortSwigger` Apprentice/Web LLM, `OWASP FinBot`, MCP poisoning, basic `Promptfoo` CI)—run as a post-Stage 04 or post-Stage 06 delta sprint skipping already-completed core labs.
  - Upgrade `OWASP LLM Top 10 2025` to 2026 Agentic (`ASI01–ASI10`) + 2026 LLM lists; note `Hacker101` 26-point private bounty invite stall caveat.

---

## 3. Side Curriculum: Free Cybersecurity Foundations (`_archive/shared-md-inputs/side-curriculum-free-cybersecurity-foundations.md`)
- **Origin:** Rebuilt from `@getuacademy`'s "Cost of learning cybersecurity in 2027" reel (Dec 16, 2026); 6 weeks, ~40–55h.
- **Net-New High-Value Material to Keep in Elective:**
  - **TCM Security `SOC 101`** (March 2025 free YouTube course, ~11h 51m): phishing header/MalDoc analysis, `tcpdump`/Wireshark, `Snort` rules.
  - **1-Page Personal Security Baseline** device/account audit (paired with Harvard CS50 Cybersecurity).
  - **Week 6 "Same Incident from Both Chairs"**: writing an offensive pentest report section alongside a defensive SOC incident ticket on the same attack.
- **Overlap & 2027 Fixes Required in Elective Contract:**
  - Swap half-paywalled `TryHackMe Cyber Security 101` references for 100% free `TryHackMe Pre Security` rooms, and replace `LetsDefend` (1 free lab hr/mo cap) with `KC7 Cyber` / `BTLO`.
  - Flag that **Heath Adams' 15h `Full Ethical Hacking Course`** dates to **July 2019** (aging VirtualBox/AD lab setup requiring local desktop RAM—not Chromebook/mobile friendly).
