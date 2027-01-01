---
branch_role: template-week-0
track: unset
current_stage: 00_setup
paused_core_stage: null
active_elective: null
active_log: null
last_completed_check: null
next_file: stages/00_setup/CONTEXT.md
---

# Active Study Pointer

- **State:** Clean Week 0 template (`main` branch — public fork baseline; Layers `0–5` ready).
- **Start here:** Branch off `main` (e.g. `git checkout -b paulo-run`), set `track:` (`fast-14w` | `standard-24w` | `slow-34w`), and open [stages/00_setup/CONTEXT.md](stages/00_setup/CONTEXT.md).
- **Elective detour rule:** When pausing a core stage for an optional branch in [electives/](electives/_index.md), move `current_stage` into `paused_core_stage`, set `active_elective`, and point `next_file` at that elective's `CONTEXT.md`. When done, clear `active_elective` and restore `current_stage`.
