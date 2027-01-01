# Session Handoff State (v2) — AI + Cybersecurity ICM Course Repository

Last Updated: January 1, 2027
Owner: Paulo Ferraz (Vancouver, BC)
Target Environment: Google Antigravity connected directly to GitHub repository

## 1. Locked Architectural Decisions

1. **Dual Purpose:** Personal study workspace (mobile reading + workstation labs) running the **14-week Builder Fast Track**, AND a forkable public curriculum supporting **Standard (24w)** and **Zero-Code Slow (34w)** beginners.
2. **Core Cost Constraint:** **$0 required cost** across core stages (`00`–`07`). Paid options (cloud droplets, exam vouchers) stay isolated behind explicit warnings in electives or post-Stage 07 career gates.
3. **Home-Base Compute Strategy:** Google AI Studio free Gemini Flash API + `Google ADK` v2.0 (`@google/adk` TypeScript & `google-adk` Python) + `Antigravity CLI` / `GitHub Copilot Free`, decoupled via **MCP**, vendor-neutral deterministic code guardrails benchmarked against Google `Model Armor`, and **`Promptfoo` + `NVIDIA garak`** running in GitHub Actions CI.
4. **ICM Workspace Form (`RinDig/icm-architect`):** **Hybrid Umbrella** separating:
   - **Catalog** routing files (`AGENTS.md` <= 60 lines; root `CONTEXT.md` ~200–500 tokens)
   - **Factory** reusable rules, templates, guardrails, and standard-library Python `_tools/` validators
   - **Sequence** 8 numbered core stages (`00` through `07`) with `Inputs -> Process -> Outputs -> Check` contracts
   - **Shelf** repeating weekly mobile/workstation study logs decoupled from track week numbers
   - **Electives** housing the 3 optional side tracks (`Free Cybersecurity Foundations`, `AI Hacking`, `Clouds Against Humanity`)

## 2. Antigravity + ICM Integration Mechanics (Verified Jan 2027)

- **Attached GitHub Repo Auto-Loading:** According to Google Antigravity Docs (`https://antigravity.google/docs/rules/`), `AGENTS.md` and `GEMINI.md` files in attached GitHub repositories load automatically in local and remote conversations (24 KB per-file cap; 20,000-token combined rule budget).
- **Avoiding the `AGENTS.md` Role Collision:** Both Antigravity and `RinDig/icm-architect` (`https://github.com/RinDig/icm-architect`) use root `/AGENTS.md` as an automatic entry point. Keep `/AGENTS.md` dedicated to the ICM workspace router (for studying and public forks), and store your build-time co-architect rule separately in `.agents/GEMINI.md`, `/GEMINI.md`, or `.agents/rules/co-architect.md`.
- **Frontmatter Trap in `.agents/rules/*.md`:** Antigravity scans only immediate `.md` children inside `.agents/rules/` (legacy `.agent/rules/` also supported) and **silently discards** any file inside `rules/` that omits YAML frontmatter or uses an unrecognized `trigger` value. Standalone `GEMINI.md` or `.agents/GEMINI.md` files stay active without requiring frontmatter.
- **Global Conflict Caution:** Avoid putting project-specific rules into global `~/.gemini/GEMINI.md`, which is shared by both Antigravity IDE and Gemini CLI (`google-gemini/gemini-cli#16058`).
- **Optional `icm-architect` Skill Install:** You can clone `https://github.com/RinDig/icm-architect` into `.agents/skills/icm-architect/` if you want its `SKILL.md` and `scripts/` (`_tools/` validators) locally accessible inside Antigravity.

## 3. Files Included in This `_handoff/` Pack

- `_handoff/00_SESSION_STATE.md` — This state, integration reference, and layer backlog.
- `_handoff/ANTIGRAVITY_RULE_WORKSHEET.md` — Scaffolded worksheet for authoring your Antigravity co-architect rule before Layer 1.
- `_handoff/inputs/break-into-ai-cybersecurity-complete-course.md` — Original Draft v1 + Jan 1, 2027 updates.
- `_handoff/inputs/side-course-ai-hacking.md` — Original 6-week Offensive AI Security draft.
- `_handoff/inputs/side-curriculum-free-cybersecurity-foundations.md` — Original 6-week $0 Cyber Foundations draft.
- `_handoff/research/ai-cybersecurity-curriculum-audit-2027-01.md` — Full January 2027 Deep Research audit, live URLs, `/10` provider scores, kill list, market data, and v2 phase spine.
- `_handoff/research/icm-and-electives-reference.md` — `RinDig/icm-architect` mechanics, Antigravity rule/skill paths, and live audit notes for all 3 electives.

## 4. Unbuilt Design Backlog (Co-Architect Layer by Layer in Antigravity)

Nothing in the repository root has been pre-generated so you own every architectural decision:

- [ ] **Layer 0 — Author & Commit Your Co-Architect Workspace Rule:**
  - Complete `_handoff/ANTIGRAVITY_RULE_WORKSHEET.md` and place it in `.agents/GEMINI.md` (or `.agents/rules/co-architect.md` with valid YAML frontmatter) so `/AGENTS.md` stays clean for ICM routing.
- [ ] **Layer 1 — Root Skeleton & Active Study Pointer (Current Checkpoint):**
  - Draft the 6–8 root-level files and top-level folders, labeling each as **Catalog**, **Sequence**, **Shelf**, or **Factory**.
  - Define where your **active study pointer** lives when pausing a core stage on mobile to detour into an `electives/` branch.
  - Run the **ICM Cold Walk Test** for both your 14-week Builder run and a clean public beginner fork.
- [ ] **Layer 2 — Root Routers (`AGENTS.md` & `CONTEXT.md`):**
  - Draft `/AGENTS.md` (~60 lines max, routing & invariants only, zero syllabus prose) and root `/CONTEXT.md` (~200–500 tokens).
- [ ] **Layer 3 — Factory Layer (`_shared/` & `_tools/`):**
  - Draft `ROE.md`, Socratic Lab Tutor prompt, `.gitignore` + Push Protection checklist, 3-track pacing map (`Fast / Standard / Slow`), weekly `Learn -> Break -> Ship` session template, and `_tools/` standard-library validators.
- [ ] **Layer 4 — Core Stage Contracts (`00` through `07`):**
  - Draft `CONTEXT.md` + `check.md` contracts for Phases 0–7 using verified 2027 sources, staggered `Google Skills` 35-credit/mo budgets, and the 4 core portfolio artefacts.
- [ ] **Layer 5 — Elective Branch Contracts (`electives/`):**
  - Draft local `CONTEXT.md` + `check.md` contracts for `Free Cyber Foundations`, `AI Hacking`, and `Clouds Against Humanity` with unlock gates, overlap skip lists, and `$0` vs. `~$12/mo` cost/teardown gates.
