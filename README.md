# Guided Learning — AI + Cybersecurity Curriculum ($0 Core)

A self-paced, forkable **AI + Cybersecurity** curriculum built with the **Interpretable Context Methodology** (`RinDig/icm-architect` Hybrid Umbrella): plain Markdown files carry state, numbered folders sequence stages, and optional side branches stay isolated behind explicit unlock and cost gates.

## Tracks ($0 Required Across Core Stages `00`–`07`)

| Track | Duration | Pace | Best For |
|---|---:|---:|---|
| `fast-14w` | 14 wks | ~10 h/wk (~140 h) | Shipping developers (TypeScript `@google/adk` / Python) |
| `standard-24w` | 24 wks | ~8 h/wk (~192 h) | General beginners (includes networking, Linux, IAM, Python bridges) |
| `slow-34w` | 34 wks | ~6.5 h/wk (~220 h) | Zero-code beginners (adds programming intro + buffer weeks) |

Full hours & staggered `Google Skills` 35-credit/month plan: [_shared/pacing-matrix.md](_shared/pacing-matrix.md).

## Start in 3 Steps (Clean Fork Workflow)

1. **Fork & branch off `main`** (`main` stays a clean Week 0 template):
   ```bash
   git checkout -b my-run
   ```
2. **Set your track in [STATUS.md](STATUS.md)** (`fast-14w` | `standard-24w` | `slow-34w`).
3. **Open [stages/00_setup/CONTEXT.md](stages/00_setup/CONTEXT.md)** and follow `Inputs → Process → Outputs → Check`. Copy [_shared/templates/study-log.md](_shared/templates/study-log.md) into `study-logs/` each week.

## Navigation

- **Active pointer (phone-friendly):** [STATUS.md](STATUS.md)
- **Workspace map:** [CONTEXT.md](CONTEXT.md) · **Agent router:** [AGENTS.md](AGENTS.md)
- **Core stages (`00`–`07`):** [stages/_index.md](stages/_index.md)
- **Optional side branches:** [electives/_index.md](electives/_index.md) — `free-cyber-foundations` (`$0`), `ai-hacking` (`$0`), `blue-team-homelab` (`$0` OSS, `16–32 GB` RAM), `clouds-against-humanity` (`$0` Stage 0 / `~$12/mo` Stage 1)
- **Safety, tools & hygiene:** [_shared/ROE.md](_shared/ROE.md) · [_shared/tool-crosswalk.md](_shared/tool-crosswalk.md) · [_shared/git-hygiene-checklist.md](_shared/git-hygiene-checklist.md)

## Using a LearnLM-Style Guided Tutor in Antigravity

This workspace includes an optional tutoring skill grounded in Google's 5 official LearnLM pedagogical principles: `.agents/skills/guided-learning-tutor/SKILL.md`. Pure learners (not editing the curriculum architecture) can remove or disable `.agents/GEMINI.md` so only the runtime [AGENTS.md](AGENTS.md) router stays active.

## Source Vaults & Verification

- `_archive/` and `_handoff/` preserve the read-only January 2027 audit, 260-URL bibliography, and original syllabus drafts — excluded from routine study loads.
- Verify link & contract health anytime with Python 3 (zero external deps):
  ```bash
  python3 -I _tools/links.py
  python3 -I _tools/build_site.py   # rebuild static GitHub Pages explorer → docs/index.html
  ```
- Enable **Settings → Pages → Source: GitHub Actions** to publish the interactive `$0` explorer (`Track × Hardware × Lane` filters, 20-row Tool Crosswalk, AI-Off Check Timer, and `STATUS.md` exporter) automatically via `.github/workflows/pages.yml` (all Actions SHA-pinned).

## License & Attribution

Original curriculum prose: **CC BY 4.0**. Original starter code: **MIT**. Upstream resources keep their own licenses — notably `Linux Journey` (`CC BY-SA 4.0`) and `Anthropic AI Fluency` (`CC BY-NC-SA 4.0`).
