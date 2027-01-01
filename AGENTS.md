# AI + Cybersecurity Guided Learning Workspace

Self-paced, $0-core ICM curriculum (`RinDig/icm-architect` Hybrid Umbrella) taking learners from zero to portfolio-ready AI + cybersecurity evidence across core stages, weekly study logs, and optional electives.

## Where things live

| Path | Role | What it holds |
|---|---|---|
| [CONTEXT.md](CONTEXT.md) | Catalog | Hybrid Umbrella map, stage spine, factory/product split |
| [STATUS.md](STATUS.md) | Pointer | Single active state (track, stage, elective detour, next file) |
| [stages/](stages/_index.md) | Sequence | Core stages `00`–`07` (`CONTEXT.md`, `output/`, `check.md`) |
| `study-logs/` | Shelf | Weekly mobile/workstation `Learn → Break → Ship` logs |
| [electives/](electives/_index.md) | Branches | Optional side tracks with unlock, skip, and cost gates |
| `_shared/` | Factory | [ROE](_shared/ROE.md), [pacing matrix](_shared/pacing-matrix.md), [tool crosswalk](_shared/tool-crosswalk.md), [git hygiene](_shared/git-hygiene-checklist.md), blank templates |
| `_tools/` | Factory | Standard-library Python checks (`links.py`, `index.py`) |
| `_archive/`, `_handoff/` | Vaults | Read-only source & audit vaults — **do not load during study runs** |
| `.agents/` | Build | Optional LearnLM tutor skill & build-time co-architect rule |

## Route by what just happened

| If | Go to | Then stop at |
|---|---|---|
| Opening cold (mobile or agent) | [STATUS.md](STATUS.md), then [CONTEXT.md](CONTEXT.md) | The single `next_file` named in `STATUS.md` |
| Starting a fork (new learner) | Branch off `main` (e.g. `my-run`) | Set `track:` in `STATUS.md`, then open [00_setup](stages/00_setup/CONTEXT.md) |
| Running a study/lab session | Active stage/elective `CONTEXT.md` (with `guided-learning-tutor` skill if available) | Log result in `study-logs/`; run stage `## Check` |
| Previous stage passed | Next numbered folder in [stages/](stages/_index.md) | That stage's `check.md` / `## Check` |
| Pausing core for an elective | Record `paused_core_stage` + `active_elective` in `STATUS.md` | Elective `CONTEXT.md` unlock & cost gate |
| Returning from an elective | Clear `active_elective`; restore `paused_core_stage` in `STATUS.md` | The paused core stage's `CONTEXT.md` |
| Asked for overall progress | Read `STATUS.md` + scan `stages/*/output/` and `check.md` | Report only files that exist on disk |

## Invariants

1. **Gate rule:** Nothing advances until the current stage's `## Check` passes (`check.md` starts with `pass` or `fail: <why>`).
2. **Context budget:** Load only `STATUS.md`, active `CONTEXT.md`, and its declared `Inputs` (< ~8,000 tokens). Never crawl `_archive/` or the whole repo.
3. **Core $0 rule:** Core stages `00`–`07` require $0. Paid labs/exams stay isolated behind explicit warnings in `electives/` or post-Stage `07`.
4. **Fork hygiene:** Keep `main` at clean Week 0 (`STATUS.md` reset, empty `study-logs/`). Live personal progress lives on a personal branch (e.g. `paulo-run`).
5. **Authorized labs only:** Follow [_shared/ROE.md](_shared/ROE.md) — never test against unowned targets or send real PII/secrets to free API tiers.
