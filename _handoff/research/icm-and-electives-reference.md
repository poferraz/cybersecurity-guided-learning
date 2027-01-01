# ICM Architecture & Elective Branches Reference Notes

## 1. Reference Architecture: `RinDig/icm-architect` (Interpretable Context Methodology)

Note: Public GitHub indexes JV's reference repository at `https://github.com/RinDig/icm-architect` (verify any local `icm-architectplus` extensions you want preserved).

### Five Core ICM Principles for This Course Workspace
1. **Three-Tier Context Routing:**
   - Tier 0 (`AGENTS.md` at repo root): ~60 lines max. Routing rules and invariants only—no course syllabus prose.
   - Tier 1 (Root `CONTEXT.md`): ~200–500 tokens mapping the pipeline, current pointer, and folder roles.
   - Tier 2 (Stage/Branch `CONTEXT.md`): Governs one active working folder at a time so mobile readers and CLI coding agents load only local context.
2. **Four Structural Folder Roles:**
   - **Catalog:** Small entry/index files pointing downward without holding course prose.
   - **Sequence:** Numbered folders (`00_...` through `07_...`) encoding execution order where `output/` feeds downstream stages.
   - **Shelf:** Flat or date/week-keyed folder of same-shaped records copied from one template (e.g., mobile/workstation weekly `Learn → Break → Ship` session logs).
   - **Factory:** Reusable rules, guardrails (`ROE.md`, Socratic rules, track pacing matrix), blank templates, and standard-library Python `_tools/` validators (link health, index sync, cold-walk checks) separated cleanly from personal learner outputs so public beginners can fork cleanly.
3. **Stage Contracts (`Inputs → Process → Outputs → Check`):**
   - Every working stage explicitly declares what prior artifacts/references to read (`Inputs`), the lab/build tasks (`Process`), exact deliverables written to `output/` (`Outputs`), and the verification gate (`check.md` / `Check`) required before advancing.
4. **Workspace Form Locked In: Hybrid Umbrella**
   - Combines a **numbered 8-stage core pipeline** (`00`–`07` for major portfolio handoffs: `v1` agent → `THREAT_MODEL.md` → FinBot VAPT → `v2` CI + SIEM detections) with a **record shelf** for weekly mobile/desktop study sessions (decoupling `Fast 14w / Standard 24w / Slow 34w` calendars from folder numbering) and isolated **`electives/` branches**.
5. **The Cold Walk Test:**
   - Opening the repo cold on a phone—or pointing a fresh Antigravity session at the root—must immediately answer two questions from the files alone: *(1) Where am I right now (including if paused mid-stage inside an elective)?* and *(2) Which single folder/file do I open next?*

---

## 2. Live Audit of the Three `electives/` Branches

Decision locked in: All three external tracks live under `electives/` as optional branches rather than bloating core `stages/`. Each elective's local `CONTEXT.md` needs an **Unlock Gate**, an **Overlap/Currency Cut List**, and an **Explicit Cost/Hardware Badge**.

### Elective A: Free Cybersecurity Foundations (`inputs/side-curriculum-free-cybersecurity-foundations.md`)
- **Duration in Draft:** 6 weeks, ~40–55h.
- **High-Value Net-New Pieces:**
  - **TCM Security `SOC 101`** (March 2025 free YouTube course, ~11h 51m): phishing header/MalDoc analysis, `tcpdump`/Wireshark, `Snort` rules.
  - **Personal Security Baseline** 1-page device/account audit (from Harvard CS50 Cybersecurity).
  - **Week 6 "Same Incident from Both Chairs"**: pairing an offensive pentest finding with a defensive SOC incident ticket on the same event.
- **Overlap & 2027 Traps to Resolve in Elective Contract:**
  - Links half-paywalled `TryHackMe Cyber Security 101` (swap references to free `Pre Security` rooms) and `LetsDefend` (1 free lab hr/mo cap; swap to `KC7 Cyber` / `BTLO`).
  - **Heath Adams' 15h `Full Ethical Hacking Course`** dates to **July 2019** (aging VirtualBox/AD setup requiring local desktop RAM—flag vintage or scope strictly to methodology + report writing).
- **Cost & Hardware Boundary:** $0 on YouTube/browser; local VirtualBox AD lab requires desktop RAM (not mobile/Chromebook friendly).

### Elective B: AI Hacking — Offensive AI Security (`inputs/side-course-ai-hacking.md`)
- **Duration in Draft:** 6 weeks, ~35–45h.
- **High-Value Net-New Pieces:**
  - **Andrej Karpathy's 1-hr `Intro to LLMs`** (tokenization and why models cannot natively separate data from instructions).
  - **Three-Tool Layer Comparison (`NVIDIA garak` vs. `Promptfoo` vs. `Microsoft PyRIT`)**: endpoint probe scanner vs. CI PR regression gate vs. adaptive multi-turn attacker-LLM orchestrator.
  - **Week 6 Reusable Personal AI Red-Team Harness** + 1-page *"How I'd Red-Team Your Agent"* methodology.
- **Overlap & 2027 Traps to Resolve in Elective Contract:**
  - ~2/3 of Weeks 1, 3, 4, and 5 duplicate Core Stages 04–06 (`PortSwigger` Apprentice/Web LLM, `OWASP FinBot`, MCP poisoning, basic `Promptfoo` CI)—scope the elective as a post-Stage 04 or post-Stage 06 delta sprint rather than repeating completed labs.
  - Upgrade `OWASP LLM Top 10 2025` reference to 2026 Agentic (`ASI01–ASI10`) + 2026 LLM lists.
  - Flag `Hacker101` 26-point private bounty invite caveat (community reports note invites often stall until valid public bugs are triaged).
- **Cost & Hardware Boundary:** $0 within free Gemini Flash API / local `Ollama` quotas.

### Elective C: Clouds Against Humanity (`https://github.com/ChiefGyk3D/Clouds-Against-Humanity`)
- **Focus:** Production DevSecOps & Zero-Trust Cloud Lab deploying a multiplayer card game across hardened cloud infrastructure.
- **High-Value Net-New Pieces:**
  - **Infrastructure-as-Code (`OpenTofu`)**, GitOps CI/CD (`Spacelift`), centralized secrets (`Doppler`), **Zero-Trust network access (`Twingate` with zero open inbound SSH/web ports)**, cloud billing budget alerts, **`OWASP Threat Dragon`** threat models, and date-stamped cost + `Lessons learned` failure logs.
- **Overlap & 2027 Traps to Resolve in Elective Contract:**
  - Assumes baseline help-desk/Linux/networking fluency (unlocks cleanly after Stage 02 Cloud IAM or post-Stage 06 as a DevSecOps capstone extension).
  - **Billing Boundary:** Reading, `OWASP Threat Dragon`, mock-provider IaC tests, and **Stage 0** (VPC + default-deny firewall) cost **$0**; **Stage 1** (two DigitalOcean droplets + Twingate connector) introduces **~$12/month** (and ~$13–$34/mo on GCP once free trial credits expire), plus strict `tofu destroy` teardown verification to prevent orphaned cloud charges.

---

## 3. Antigravity IDE + `RinDig/icm-architect` Wiring Notes (Verified Jan 2027)

- **`RinDig/icm-architect` Repository Layout (`https://github.com/RinDig/icm-architect`):**
  - 23 files (~945 lines, MIT license): `SKILL.md` (method router), `references/` (loaded on demand), `assets/templates/` (`CONTEXT.md`, `bundle-schema.md`, `claim.md`), and `scripts/` (standard-library Python 3 copied into a workspace's `_tools/` folder to verify links/input paths, render an interactive workspace graph, generate indexes, and check quotes).
  - Installable directly as an Agent Skill at `.agents/skills/icm-architect/` in your repo (keep folder name `icm-architect` matching the skill name).
- **Antigravity Rule Hierarchy (`https://antigravity.google/docs/rules/`):**
  - `/AGENTS.md`, `/GEMINI.md`, `/.agents/AGENTS.md`, and `/.agents/GEMINI.md` load automatically in local and attached-GitHub remote sessions without YAML frontmatter.
  - `/.agents/rules/*.md` (flat directory scan only) requires valid YAML frontmatter declaring `trigger` (invalid camelCase triggers like `alwaysOn` are silently discarded).
  - Separating your build-time co-architect rule (`.agents/GEMINI.md`) from your runtime ICM entry router (`/AGENTS.md`) lets you delete or toggle `.agents/GEMINI.md` cleanly when publishing for beginners.
