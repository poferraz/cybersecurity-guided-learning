# Break Into AI + Cybersecurity: January 2027 Live Audit & Reference Findings

Date Stamp: January 1, 2027
Target Context: Paulo Ferraz (Vancouver, BC; shipping Next.js/TypeScript builder + public beginner-finishable open-source curriculum; $0-first constraint).

## 1. Executive Verdict & Five Structural Changes

Verdict on Draft v1: **NO as written for a single 16-week beginner calendar; YES WITH FIVE STRUCTURAL CHANGES.**
Summing verified course durations alongside conservative lab baselines in Draft v1 (+ both Jan 1, 2027 update blocks) yields **219.2 raw listed hours** and roughly **343.5 realistic beginner hours** once SSH setup, CTF retries, and write-ups are included (roughly 8–13 months at 6–10 hrs/week).

### The Five Structural Changes
1. **Three-Track Pacing Split:**
   - **Builder Fast Track:** ~14 weeks @ 10 hrs/wk (~140h, $0) for shipping developers (TypeScript `@google/adk` + Python automation, Docker `OWASP Juice Shop` & `FinBot` source audits).
   - **Standard Beginner Track:** ~24 weeks @ 8 hrs/wk (~192h, $0) with full networking, Linux, HTTP/REST, Cloud IAM, and `Kaggle Python` bridges.
   - **Zero-Code Slow Track:** ~34 weeks @ ~6.5 hrs/wk (~220h, $0) adding `Kaggle Intro to Programming` (5h), `picoCTF Webshell` warm-up, and +1 buffer week per heavy lab phase.
2. **Market Retargeting (Canada / Vancouver / Remote):**
   - Standalone "AI Security Engineer" titles typically ask for 3–10+ years of SWE, AppSec, or cloud security experience (Affirm Vancouver $173K–$233K CAD; Amazon AWS AISEC Vancouver; TD Bank $125.5K–$154K CAD, 5–10 yrs; Celestica $132.7K–$182.7K CAD, 10+ yrs; Scotiabank 3+ yrs; Fluid Workforce $92K–$118K CAD, 5+ yrs SWE; Apple Seattle $175K–$308.5K USD, 6+ yrs).
   - Real entry/pivot doors:
     (a) **Early-Career AppSec / DevSecOps** for builders (e.g., Rivian Vancouver, 2+ yrs or Go/Python/CI/CD; Rival Tech Vancouver $75K–$95K CAD w/ SOC 2 / ISO 27001 / ISO 42001).
     (b) **AI-Augmented SOC / Security Automation** (e.g., Deloitte Canada remote *Cyber Agentic AI Analyst*, 1–2 yrs exp, $58K–$96K CAD).
     (c) **Junior Technical Compliance / SOC Analyst** (Metro Vancouver $52.9K–$80K CAD entry; $112.2K–$147.2K CAD mid-level: Long View, Mark Anthony, Dometic, Lululemon GRC, Fortinet New Grad $86K–$106K CAD).
3. **Eliminate Hidden Paywalls & Prerequisite Cliffs:**
   - Replace half-paywalled `TryHackMe Cyber Security 101` (45h 48m, ~50% Premium @ ~$17–$18.11/mo USD) with 100% free `TryHackMe Pre Security` (19h 10m, `https://tryhackme.com/path/outline/presecurity`).
   - Add Week 1 Git `.gitignore` + **GitHub Push Protection**, Week 7 `APIsec University: API Security Fundamentals` (`https://au.apisec.ai/courses`) + 3 `Google Skills` IAM/Service Account labs (`https://www.skills.google/course_templates/645`), and Week 8 `Kaggle Learn: Python` (5h, `https://www.kaggle.com/learn/python`).
   - Build on free **Google AI Studio Gemini Flash API keys** (5–15 RPM, up to 1,000 req/day at $0; no card, though inputs may train models—never send real PII/secrets) instead of OpenAI API ($5 USD prepaid minimum) or `Claude Code` ($20+/mo Pro plan).
   - Stagger `Google Skills` live GCP labs across separate calendar months to stay inside the **35 credits/month** free Starter cap (unpausable lab timers: read instructions before clicking `Start Lab`).
4. **Upgrade Taxonomies, MCP Labs & Red-Team Tooling to 2027 Standards:**
   - Upgrade from `OWASP LLM Top 10 (2025)` (published Nov 2024) to **`OWASP Top 10 for Agentic Applications 2026` (`ASI01`–`ASI10`, `https://genai.owasp.org/top-10-for-agentic-applications-2026/`)** and **`OWASP LLM Top 10: 2026` (`https://genai.owasp.org/top-10-for-llm-applications-2026/`)**, plus **`MITRE ATLAS`** (`https://atlas.mitre.org/`), **`NIST AI RMF 1.0 / AI 600-1`**, and **`OWASP AI Exchange`** (`https://owaspai.org/docs/1_general_controls/`).
   - Add **PortSwigger `MCP server vulnerabilities`** (6 free labs, `https://portswigger.net/web-security/mcp`), **PortSwigger `Web LLM attacks`** (8 free labs, `https://portswigger.net/web-security/llm-attacks`), and **Lakera `Gandalf: Agent Breaker`** (`https://gandalf.lakera.ai`).
   - Test with **`Promptfoo`** (`https://github.com/promptfoo/promptfoo`, MIT CLI, 10,000 free red-team probes/mo) and **`NVIDIA garak`** (`https://github.com/NVIDIA/garak`, Apache-2.0).
5. **Replace Crippled SOC Trials with Free KQL Hunting & CI Guardrails:**
   - Cut `LetsDefend` from required core (post-Sept 2025 Hack The Box acquisition, Free Basic limits hands-on labs to **1 hour/month** and 15 alerts/mo).
   - Replace with **`KC7 Cyber`** (100% free nonprofit KQL investigations in Azure Data Explorer, `https://kc7cyber.com/`).
   - Benchmark deterministic custom-code authz/schema controls against Google **`Model Armor`** (which evaluates single-turn and does not decode Base64/hex payloads) and enforce `promptfoo eval --no-share --fail-on-error` inside **GitHub Actions CI**.

---

## 2. Explicit Kill List (Cut or Demoted from Draft v1)

1. **`Hugging Face LLM Course` Chapters 2–4 (CUT):** 20+ hours of PyTorch tensor preprocessing and `AdamW` fine-tuning (`https://huggingface.co/learn/llm-course/chapter3/4`) cause non-coder attrition and are absent from non-research AI security job ads. Keep Chapter 1 (~2.5h) + `Hugging Face Agents Course` Unit 1 (~4h, `https://huggingface.co/learn/agents-course/unit1/introduction`).
2. **`TryHackMe Cyber Security 101` Paywalled Rooms (REPLACED):** Swap for 100% free `TryHackMe Pre Security` (`https://tryhackme.com/path/outline/presecurity`) + unlimited OpenVPN.
3. **`LetsDefend` Free Tier (CUT FROM CORE):** 1 hr/mo lab cap (`https://help.hackthebox.com/en/articles/14961689-letsdefend-subscriptions`); replaced by `KC7 Cyber` (`https://kc7cyber.com/`).
4. **Anthropic `Claude Code 101` & `Claude Code in Action` (DEMOTED TO OPTIONAL):** Require $20+/mo Claude plan or prepaid API key; replaced in $0 core by `Antigravity CLI` (free weekly quota after Gemini CLI's June 18, 2026 personal-login shift) / `GitHub Copilot Free` (2,000 completions/mo) + `Google ADK` v2.0.
5. **Duplicate Phase 0 & Phase 6 Vendor Intro Modules (TRIMMED):** Cut overlapping `OpenAI AI Foundations`, `Gemini in Workspace`, `Streamlit/Flutter` side-courses, and `OpenAI Scope/Optimize` lectures (~8h saved).
6. **`OWASP LLM Top 10 (2025)` Standalone (UPGRADED):** Upgraded to 2026 Agentic (`ASI01–ASI10`) + 2026 LLM Top 10.
7. **`ISC2 CC` ("Free Cert"), `freeCodeCamp InfoSec` & `GitHub Secure Code Game Seasons 3–4` (REJECTED):** ISC2 ended free CC exam waivers May 20, 2026 (now $199 USD exam + $50/yr AMF); `freeCodeCamp InfoSec` carries an unmaintained banner teaching deprecated HelmetJS v3; `GitHub Secure Code Game` Seasons 3–4 (LLM/ProdBot) are paused/read-only due to model drift (Season 2 remains live and free).

---

## 3. Verified Provider & Tool Audit Summary (Jan 2027)

Scores (/10) follow: **BF** (Beginner Fit) · **HO** (Hands-On Depth) · **FG** (Free-Tier Generosity) · **CU** (Currency) · **CS** (Credential Signal) · **VT** (Vendor Transferability).

### Core & Draft v1 Sources
- **OpenAI Academy** (`https://academy.openai.com/en/public/content`, list: `https://help.openai.com/en/articles/20001270-openai-academy-courses`): Free w/ ChatGPT login; API requires $5 USD prepaid min. Scores: `9·5·9·9·3·7` — KEEP (Trimmed: `RAG` 100m, `Agentic Systems` 110m, `Evaluate AI Apps` 70m).
- **Anthropic Claude Academy** (`https://academy.claude.com/`, `Claude 101` 1.5h at `https://academy.claude.com/courses/claude-101`): Free browse; `Claude Code` paywalled. Scores: `8·6·6·10·3·8` — KEEP (`Claude 101` + `Intro to MCP`).
- **Cisco Networking Basics** (`https://www.netacad.com/courses/networking-basics?courseLang=en-US`): 100% free, 22h, 17 modules + final exam. Scores: `9·7·10·8·4·10` — KEEP (Core Phases 1–2).
- **OverTheWire: Bandit** (`https://overthewire.org/wargames/bandit/`): 100% free SSH wargame, 34 levels (Levels 27–32 use `git`). Scores: `8·10·10·8·1·10` — KEEP (Core Phases 1–2).
- **Linux Journey (LabEx)** (`https://labex.io/linuxjourney`): Redirected from `linuxjourney.com`; 100% free CC BY-SA 4.0 w/ browser terminal. Scores: `10·8·10·9·1·10` — KEEP (Core companion to Bandit).
- **TryHackMe Pre Security** (`https://tryhackme.com/path/outline/presecurity`): 19h 10m, 31 labs, 100% free. Scores: `9·9·9·9·4·9` — KEEP (Replaces half-paywalled `Cyber Security 101`).
- **Hugging Face LLM Course** (`https://huggingface.co/learn/llm-course/chapter1/1`): Free; Ch 3 hits PyTorch `AdamW`. Scores: `4·8·10·9·1·9` — KEEP Ch 1 only; CUT Ch 2–4.
- **Hugging Face Agents Course** (`https://huggingface.co/learn/agents-course/unit1/introduction`): Free, 3–4h/unit, HF Spaces. Scores: `7·9·10·9·4·10` — KEEP Unit 1.
- **Microsoft Learn: AI Security Fundamentals** (`https://learn.microsoft.com/en-us/training/paths/ai-security-fundamentals`): Free, 2h 10m, 3 reading/quiz modules, 0 labs. Scores: `9·1·10·8·3·9` — KEEP (Phase 4 intro).
- **OWASP GenAI Top 10 (2026)** (`https://genai.owasp.org/top-10-for-agentic-applications-2026/`, `https://genai.owasp.org/top-10-for-llm-applications-2026/`): Free global standards (`ASI01–ASI10` + `LLM01–LLM10:2026`). Scores: `8·2·10·10·1·10` — UPGRADE & KEEP.
- **OWASP FinBot CTF + Guided ACS Defense Lab** (`https://owasp-finbot-ctf.org/`, `https://github.com/GenAI-Security-Project/finbot-ctf`, `https://owasp-genai-acs.org/docs/labs/finbot/`): Hosted CTF free in browser (19 challenges w/ MCP); ACS lab runs on Docker (6–8 GB RAM) w/ recorded responses at $0. Scores: `7·10·10·10·3·10` — KEEP + ADD ACS LAB.
- **PortSwigger Web Security Academy** (`https://portswigger.net/web-security/all-topics`, `llm-attacks`, `mcp`): 100% free, 250+ live labs incl. 8 Web LLM + 6 MCP server labs. Scores: `7·10·10·10·2·10` (BSCP CS: 8) — KEEP & EXPAND.
- **CyberDefenders** (`https://cyberdefenders.org/blue-team-labs/`): 84+ free community BlueYard DFIR labs; 5h lifetime Trial Labs cap. Scores: `5·9·7·9·2·9` — KEEP (Targeted Phase 6/7).
- **Professor Messer (`SY0-801`)** (`https://www.professormesser.com/sy0-801-certification-course/`): Free videos for Security+ V8 (`SY0-801`, launched Nov 17, 2026; `SY0-701` retires June 11, 2027); reseller voucher ~$395 USD ($439 list). Scores: `8·1·9·10·1·10` (Paid Sec+ CS: 9) — OPTIONAL Phase 7.
- **Google Skills** (`https://www.skills.google/`): Migrated from `cloudskillsboost.google`; free Starter gives **35 credits/month**; video courses = 0 credits (`Intro GenAI` `course_templates/536`, `Intro LLMs` `paths/118`, `Model Armor Course` `course_templates/1385`); live GCP labs consume credits (`Cloud Security IAM` `course_templates/645`, `Function Calling` `course_templates/959`, `Active Shielding` `focuses/164909` = 5 cr, `Sanitize w/ Model Armor` `focuses/167199` = 4 cr, `Protect AI Workloads` `course_templates/1889`). Scores: `8·9·7·10·5·6` — KEEP (Staggered across Months 2, 3, and 5).

### High-Value Added Sources
- **picoCTF Webshell** (`https://webshell.picoctf.org/`): Free browser shell fallback for SSH/Chromebooks (`10·9·10·9·2·9`).
- **KC7 Cyber** (`https://kc7cyber.com/`, `KQL 101` + `A Rap Beef`): 100% free nonprofit KQL SIEM breach hunting (`10·9·10·10·4·8`).
- **Blue Team Labs Online (BTLO)** (`https://blueteamlabs.online/`): Free downloadable DFIR challenges + 10h/mo browser cap (`7·9·8·9·3·9`).
- **OWASP Juice Shop** (`https://github.com/juice-shop/juice-shop`): Free MIT TypeScript/Node/Express/Angular vulnerable web app (`7·10·10·10·2·10`).
- **GitHub Skills: Secure Code Game Season 2** (`https://github.com/skills/secure-code-game`): Free in Codespaces (60h/mo free cap); CodeQL patching (`8·9·9·7·3·9`).
- **APIsec University** (`https://au.apisec.ai/courses`): Free `API Security Fundamentals` & `MCP Security Fundamentals` (`9·4·9·10·3·9`).
- **Kaggle Learn (`Python` & `Intro to Programming`)** (`https://www.kaggle.com/learn/python`, `intro-to-programming`): Free 5h interactive browser notebooks (`10·8·10·8·2·10`).
- **Google ADK v2.0** (`https://docs.cloud.google.com/gemini/platform/build/adk`, `https://github.com/google/adk-python`, `https://github.com/google/adk-js`): Free open-source Python & TypeScript agent SDK w/ callback guardrails & MCP (`8·10·10·10·1·8`).
- **Lakera `Gandalf: Agent Breaker`** (`https://gandalf.lakera.ai`): Free 10-scenario enterprise indirect injection / MCP / memory game (`10·9·10·10·1·10`).
- **`Promptfoo`** (`https://github.com/promptfoo/promptfoo`, `https://www.promptfoo.dev/docs/red-team/owasp-agentic-ai/`): Free MIT CLI, CI `--fail-on-error`, 10k probes/mo (`8·10·10·10·1·10`).
- **`NVIDIA garak`** (`https://github.com/NVIDIA/garak`): Free Apache-2.0 LLM vulnerability scanner (`7·10·10·10·1·10`).
- **`Microsoft PyRIT`** (`https://github.com/microsoft/PyRIT` — note `Azure/PyRIT` is archived): Free MIT multi-turn adversarial orchestrator (`5·10·10·10·1·10`).
- **Microsoft `AI Red Teaming 101`** (`https://www.youtube.com/watch?v=DwFVhFdD2fs`): Free 10-episode YouTube series (`9·3·10·9·1·10` for videos; Docker labs require paid Azure OpenAI deployments).
- **Dreadnode `Crucible`** (`https://crucible.dreadnode.io`): Free sign-up, 50+ AI/ML CTF challenges w/ API endpoints (`6·10·9·10·3·10`).
- **Damn Vulnerable MCP Server (`DVMCP`)** (`https://github.com/harishsg993010/damn-vulnerable-MCP-server`): Free Docker MCP exploit lab (`6·10·10·10·1·10`).
- **`flAWS2.cloud`** (`http://flaws2.cloud/`): Free zero-signup AWS IAM/serverless Attacker + CloudTrail Defender tracks (`7·10·10·7·1·8`).

---

## 4. Phase Spine & Four Core Portfolio Artefacts (Course v2 Reference)

- **Phase 0 (Wk 1 — 8h Std | 5h Fast | 10h Slow):** Environment, Git `.gitignore` + Push Protection, `ROE.md`, Socratic Tutor setup, `Google Skills` GenAI/LLM intros + `Claude 101`.
- **Phase 1 (Wks 2–4 — 24h Std | 16h Fast | 28h Slow):** 3-Week Cyber Fit Gate — Cisco Networking Basics (Mods 1–8) + LAN map; Linux Journey `Grasshopper` + Bandit 0–15 (`picoCTF Webshell` fallback); `TryHackMe Pre Security` (Sec 1, 3, 6). Stop at $0 if no spark.
- **Phase 2 (Wks 5–8 — 32h Std | 18h Fast | 42h Slow):** Foundations — Cisco Mods 9–17 + **Wireshark annotated HTTPS capture (`Artefact #0`)**; Linux Journey `Journeyman` + Bandit 15–26 (27–32 Git for Fast Track); `APIsec API Fundamentals` + 3 `Google Skills` IAM/Service Account labs (~8–10 credits, Month 2); `Kaggle Python` (5h) + audited Gemini Flash API CLI client.
- **Phase 3 (Wks 9–12 — 32h Std | 22h Fast | 36h Slow):** Build AI Agents & MCP — HF LLM Ch 1 + HF Agents Unit 1 + `Google Skills` Function Calling (~10–12 credits, Month 3); 3-tool `Google ADK` v2.0 agent; decouple tools into local MCP server (`Claude Academy Intro to MCP` + `APIsec MCP Security`); add untrusted doc RAG (`OpenAI Academy` RAG + Agentic Systems) and tag **`v1.0-baseline`**.
- **Phase 4 (Wks 13–14 — 16h Std | 12h Fast | 18h Slow):** Threat Modeling — MS `AI Security Fundamentals`, `OWASP Agentic 2026 (ASI01–ASI10)`, `OWASP LLM 2026`, `MITRE ATLAS`, `NIST AI 600-1` & `OWASP AI Exchange` → commit in-repo **`THREAT_MODEL.md` (`Core Artefact #1`)**.
- **Phase 5 (Wks 15–18 — 32h Std | 26h Fast | 34h Slow):** Attack in Labs — MS `AI Red Teaming 101` videos + `Lakera Agent Breaker` + `PortSwigger Web LLM attacks`; `PortSwigger` server-side Apprentice sinks (+ Docker `Juice Shop` for Fast Track); `PortSwigger MCP server vulnerabilities` (+ attack own `v1.0-baseline` MCP); `OWASP FinBot CTF` → publish **Client-Style FinBot Agentic VAPT Report (`Core Artefact #2`)**.
- **Phase 6 (Wks 19–22 — 32h Std | 26h Fast | 34h Slow):** Defend, CI Red-Team & SOC Telemetry — `OWASP FinBot ACS Defense Lab` + rebuild **`v2.0-hardened`** (token-bound MCP identity, Pydantic/Zod schemas, ADK human-in-the-loop approval callbacks, RAG data delimiters, loop/token kill switch); `Google Skills Model Armor` course + 3 GCP labs (~14 credits, Month 5) + Custom Code vs. `Model Armor` catch/miss matrix; **`Promptfoo` (`--fail-on-error`) + `garak` in GitHub Actions CI (`Centrepiece Artefact #3`)**; `KC7 Cyber` (`KQL 101` + `A Rap Beef`) + 1 `CyberDefenders`/`BTLO` DFIR case + 3 KQL/SIEM detection rules over `v2.0` logs.
- **Phase 7 (Wks 23–24 — 16h Std | 15h Fast | 18h Slow):** Specialized Lane Sprint (**`Core Artefact #4`**: AppSec `Secure Code Game S2` PR; Offensive `Crucible` + `PyRIT` notebook; SOC `KC7`/`flAWS2` IR reports + triage script; or GRC `ISO 42001` / `NIST AI 600-1` audit matrix + AUP + Launch Memo) + 3-layer GitHub portfolio polish + conditional cert gate (`$0` default; Microsoft `SC-200` $165 USD for SOC; `Security+ SY0-801` ~$395 USD only if HR-filtered; `PortSwigger BSCP` $598 USD in Year 2 for AppSec) + Vancouver community loop (`OWASP Vancouver`, `ISACA Vancouver`, `BSides Vancouver` June 6–7, 2027 at SFU Harbour Centre).

---

## 5. Open / Unverified Items to Re-Check Logged-In

1. Exact room-by-room Free vs. Subscription flags inside `TryHackMe Cyber Security 101` (logged-out outline hides tags; `Pre Security` verified 100% free).
2. Exact aggregate credit sum across all sub-labs of `Protect AI Workloads with Model Armor` (`course_templates/1889`) and `Get Started with Sensitive Data Protection` (`course_templates/750`) when logged into `skills.google`.
3. `Gemini CLI` vs. `Antigravity CLI` unpaid daily Flash request limit discrepancy (docs showed 250/day vs. 1,000/day in late Dec 2026).
4. `CyberDefenders` logged-in Pro price and monthly cloud-hour allowance vs. 5-hour lifetime Trial Labs cap.
5. Hosted `owasp-finbot-ctf.org` concurrent cohort rate limits (local Docker + zero-key ACS lab serve as fallbacks).
6. Vancouver Public Library (`vpl.ca`) logged-in 2027 cardholder access to LinkedIn Learning / Gale Presents: Udemy.
