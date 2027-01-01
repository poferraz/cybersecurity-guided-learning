---
title: "blue-team-homelab — Self-Hosted SOC, DFIR & RE Lab ($0 OSS, 16GB+)"
description: "Optional homelab stack: Wazuh 5.0, Velociraptor, Zeek 9.0, Prowler 5, Shuffle, OpenCTI/MISP, and Ghidra/OST2."
type: elective
elective: blue-team-homelab
cost: "$0 software (16–32 GB RAM homelab recommended)"
hardware_tier: "homelab-16gb"
lanes: "soc,red-team"
unlock: "After Core Stage 02_foundations or 06_defend-ci"
---

# Elective: Blue-Team Homelab (`$0` OSS, `16–32 GB RAM`)

One job: graduate from browser-based SIEM practice (`KC7 Cyber`) to **running and wiring real open-source security infrastructure** on a home mini-PC, desktop, or dedicated VM — without breaking the core `$0` laptop guarantee.

> **HARDWARE WARNING ("FREE SOFTWARE ≠ FREE TO RUN")**  
> Check measured footprints in [`_shared/tool-crosswalk.md`](../../_shared/tool-crosswalk.md) before spinning up containers: `Wazuh 5.0` all-in-one needs **4 vCPU / 8 GB RAM / 50 GB disk**, `OpenVAS` appliances ask for **8–12 GB RAM / 500 GB disk**, `Shuffle` adds **~4 GB RAM**, and `OpenCTI` idles at **3.39 GiB** (vs. `MISP` **1.65 GiB**; 8–16 GB recommended). Do **not** start this stack on an 8 GB laptop or Chromebook.

## Inputs
- Reference (every run): `../../STATUS.md`
- Reference (every run): `../../_shared/ROE.md`
- Reference (every run): `../../_shared/tool-crosswalk.md`
- Working (optional, if built in core): `../../stages/06_defend-ci/output/detections/`

Do NOT load: `_archive/`, `_handoff/`, or unrelated electives.

## Process (Pick ONE Module — Don't Install Everything at Once!)
1. **Module A — Core Detection Stack (`Wazuh 5.0` + `Zeek 9.0` + `Velociraptor`):**
   - Deploy **Wazuh** (GPLv2, https://documentation.wazuh.com/current/quickstart.html) in Docker (`vm.max_map_count >= 262144`) with 1 test Linux/Windows VM agent.
   - Replay a sanitized practice PCAP through **`Zeek 9.0 LTS`** (`zeek -r`, https://zeek.org/) + `jq` (or run **`Security Onion`** if you have 16+ GB RAM).
   - Install **`Velociraptor`** (AGPL-3.0, https://www.rapid7.com/products/velociraptor/) to run 2 VQL forensic hunts — document clearly why it is a *DFIR/hunting* tool rather than a blocking NGAV/EDR replacement.
2. **Module B — Cloud Posture & SOAR (`Prowler 5` + `Shuffle`):**
   - Audit a personal sandbox account or mock IaC config with **`Prowler 5`** (Apache-2.0, https://github.com/prowler-cloud/prowler) — never point scanners at accounts you do not own.
   - Optionally wire 1 alert-enrichment webhook playbook in **`Shuffle`** (AGPL-3.0) or compare it against a lightweight Python/`Google ADK` triage script.
3. **Module C — Threat Intel via MCP (`MISP` vs. `OpenCTI`):**
   - Compare **`MISP`** (https://www.misp-project.org/) vs. **`OpenCTI`** (https://filigran.io/guides/detect-and-hunt/open-source-siem-platforms) data models (event IOCs vs. STIX 2.1 graph). Optional advanced lab: expose read-only MCP queries with **human-gated writes** (pattern: https://brandefense.io/blog/opencti-vs-misp-ai-agent/).
4. **Module D — Reverse Engineering Detour (`Ghidra 12.2` + `OST2`):**
   - Only if pivoting to malware analysis/vuln research: start *OpenSecurityTraining2 `Arch1001`* (https://ost2.fyi/) and inspect benign self-compiled binaries in **`Ghidra`** (no live malware on your host OS!).

## Outputs
- `homelab-architecture.md` (resource budget, RAM measured, attack/detection test) → `output/`
- `check.md` → `./check.md`

## Check
**AI-off ROE + reproducibility check:** Confirm zero real home IPs/credentials/malware samples are committed, explain cold the difference between **SIEM (`Wazuh`), DFIR hunting (`Velociraptor`), passive NSM (`Zeek`), static scanning (`Trivy`), and eBPF runtime (`Falco`)**, and document measured RAM/disk usage. Write `pass` / `fail: <why>` in `check.md`, then **return to core**: clear `active_elective` and restore `paused_core_stage` in [STATUS.md](../../STATUS.md).
