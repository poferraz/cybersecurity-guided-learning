# External Architecture Reference: `RinDig/icm-architect` (Interpretable Context Methodology)

- **Repository URL:** https://github.com/RinDig/icm-architect (MIT License; 23 files, ~945 lines; author: JV / RinDig)
- **Underlying Paper:** *Interpretable Context Methodology: Folder Structure as Agent Architecture* (Van Clief & McDermott)
- **Note on Naming:** Public GitHub indexes this repository under `RinDig/icm-architect` (if you maintain a local `icm-architectplus` extension, carry over any custom templates you use there).

## 1. Core ICM Mechanics

1. **Folder Structure as Agent Architecture:** Numbered folders carry sequencing, directory hierarchy scopes context, and plain Markdown files hold state so one agent reading the right file at the right moment—or a human opening the repo cold on mobile—sees current state without vendor lock-in.
2. **Default Entry File (`/AGENTS.md`):**
   - Plain Markdown entry router (~60 lines max, zero domain/syllabus prose).
   - Routes downward to root `CONTEXT.md` (~200–500 tokens), which points to one active working stage or elective `CONTEXT.md` at a time.
3. **Four Structural Classifications:**
   - **Catalog:** Small routing/index files pointing downward.
   - **Sequence (Contract Stages):** Numbered working folders (`00_...` through `07_...`) governed by explicit `Inputs -> Process -> Outputs -> Check` contracts where deliverables in `output/` feed downstream stages and every step ends at a verification check (`check.md`).
   - **Shelf:** Flat or date/week-keyed folder of same-shaped files copied from one shared starter template (such as repeating mobile/workstation weekly `Learn -> Break -> Ship` study logs).
   - **Factory:** Stable rules, blank templates (`assets/templates/`), guardrails, and optional standard-library Python 3 `_tools/` scripts kept cleanly separated from personal product/run outputs so public beginners can fork a clean workspace.
4. **The Cold Walk Test:**
   - Validation gate for every ICM build: an agent (or human on mobile) with zero prior conversation memory must open `/AGENTS.md`, orient to the active study pointer, execute the next step, and report status from the files alone.

## 2. Installing `icm-architect` Inside Google Antigravity

- Keep the folder named `icm-architect` (the Agent Skills spec requires the folder name to match the skill name):
  - **Workspace-scoped install:** `npx skills add RinDig/icm-architect -a antigravity` or `git clone https://github.com/RinDig/icm-architect.git .agents/skills/icm-architect`
  - **Included inside the skill:** `SKILL.md` (method router), `references/` (loaded on demand), `assets/templates/` (`CONTEXT.md`, `bundle-schema.md`, `claim.md`), and `scripts/` (standard-library Python 3 utilities copied into `_tools/` to verify links/input paths, draw an interactive workspace graph, generate indexes, and check quotes).
