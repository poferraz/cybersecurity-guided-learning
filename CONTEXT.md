# AI + Cybersecurity Curriculum — Workspace Map

Flow: **Pick track (`fast-14w` / `standard-24w` / `slow-34w`) → Run Stages `00`–`07` → Log weekly `Learn → Break → Ship` sessions → Detour into optional `electives/` → Ship 4 core portfolio artefacts.**

## Core Pipeline (`stages/` — $0 required)

| Stage | Job |
|---|---|
| [00_setup](stages/00_setup/CONTEXT.md) | Tooling, git hygiene, ROE, AI fluency |
| [01_fit-gate](stages/01_fit-gate/CONTEXT.md) | 3-week networking, Linux, and security taster |
| [02_foundations](stages/02_foundations/CONTEXT.md) | HTTP, Wireshark, IAM, Python CLI client |
| [03_build-agent](stages/03_build-agent/CONTEXT.md) | Build 3-tool ADK + MCP agent (`v1.0`) |
| [04_threat-model](stages/04_threat-model/CONTEXT.md) | OWASP 2026 + ATLAS `THREAT_MODEL.md` |
| [05_attack-labs](stages/05_attack-labs/CONTEXT.md) | PortSwigger, MCP attacks, FinBot VAPT report |
| [06_defend-ci](stages/06_defend-ci/CONTEXT.md) | Hardened `v2.0`, Model Armor, Promptfoo/garak, KQL |
| [07_launch](stages/07_launch/CONTEXT.md) | Lane sprint, portfolio polish, Vancouver loop |

## Optional Side Branches (`electives/`)

- [free-cyber-foundations](electives/free-cyber-foundations/CONTEXT.md) — CS50 Cyber, TCM `SOC 101`, dual-chair incident (`$0`; VirtualBox needs desktop RAM).
- [ai-hacking](electives/ai-hacking/CONTEXT.md) — Karpathy LLM intro, `garak`/`Promptfoo`/`Inspect AI`/`PyRIT` (`$0`).
- [blue-team-homelab](electives/blue-team-homelab/CONTEXT.md) — Wazuh 5.0, Velociraptor, Zeek 9.0, Prowler 5, OpenCTI/MISP (`$0` OSS; `16–32 GB` RAM).
- [clouds-against-humanity](electives/clouds-against-humanity/CONTEXT.md) — OpenTofu, Spacelift, Doppler, Twingate Zero-Trust (`$0` Stage 0; `~$12/mo` Stage 1 + teardown).

## Factory vs. Product

- **Factory (stable):** `_shared/` ([ROE](_shared/ROE.md), [pacing matrix](_shared/pacing-matrix.md), [tool crosswalk](_shared/tool-crosswalk.md), blank templates) and `_tools/` (`links.py`, `index.py`).
- **Product (per learner):** `stages/*/output/`, `check.md`, and `study-logs/` records copied from template.
- **Vaults (read-only provenance):** `_archive/` and `_handoff/` sit outside routine step loads.

## Status & Fork Rule

- Active pointer: [STATUS.md](STATUS.md). Complete = real deliverable in `output/` + `check.md` starting with `pass` (`.gitkeep` never counts).
- `main` stays a clean Week 0 template for public forks; live personal runs live on a separate branch (e.g. `paulo-run`).
