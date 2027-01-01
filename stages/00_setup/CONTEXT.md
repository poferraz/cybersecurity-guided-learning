---
title: "00_setup — Tooling, Hygiene & AI Fluency"
description: "Set up personal branch, ROE, secret hygiene, LearnLM tutor, and AI fluency ($0, Month 1)."
type: stage
stage: 00_setup
cost: "$0"
hours: "Fast 5h | Std 8h | Slow 10h"
hardware_tier: "browser-only"
lanes: "all"
---

# 00_setup — Tooling, Hygiene & AI Fluency

One job: establish a safe, fork-clean study workspace and build baseline AI fluency before touching security labs.

## Inputs
- Reference (every run): `../../STATUS.md`
- Reference (every run): `../../_shared/ROE.md`
- Reference (every run): `../../_shared/pacing-matrix.md`
- Reference (every run): `../../_shared/git-hygiene-checklist.md`
- Working (this run): `../../_shared/templates/study-log.md` (copy into `../../study-logs/`)

Do NOT load: `_archive/`, `_handoff/`, other stages, or `electives/`.

## Process
1. Create your personal branch off `main` (e.g. `git checkout -b paulo-run`), set `track:` in `STATUS.md`, and complete `_shared/git-hygiene-checklist.md` (enable GitHub Secret scanning + **Push protection**).
2. Read `_shared/ROE.md` and copy `_shared/templates/study-log.md` to start your first `Learn → Break → Ship` log.
3. Complete **$0, 0-credit** AI fluency courses (Month 1):
   - Google Skills *Introduction to Generative AI*: https://www.skills.google/course_templates/536
   - Google Skills *Introduction to Large Language Models*: https://www.skills.google/paths/118
   - Anthropic Claude Academy *Claude 101*: https://academy.claude.com/courses/claude-101
4. Activate `.agents/skills/guided-learning-tutor/SKILL.md` (or paste its rules into your chosen AI tutor) and test one retrieval-practice prompt on tokens, context windows, and hallucinations.
5. Write `week01-llm-trust-boundaries.md` in `output/` summarizing tokens, context, hallucinations, and why an LLM cannot natively separate untrusted data from instructions.

## Outputs
- `week01-llm-trust-boundaries.md` → `output/`
- `check.md` → `./check.md` (copied from `../../_shared/templates/check.md`)

## Check
**AI-off self-check:** Close your AI chat and explain tokens, context, hallucination, and why an LLM is not a database without notes — and verify GitHub Push Protection is enabled on your personal repo. Write `pass` (or `fail: <why>`) on line 1 of `check.md`, update `STATUS.md` to `01_fit-gate`, and open [01_fit-gate](../01_fit-gate/CONTEXT.md).
