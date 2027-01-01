---
title: "clouds-against-humanity — Zero-Trust DevSecOps Lab ($0 / ~$12/mo)"
description: "OpenTofu, Spacelift, Doppler, and Twingate Zero-Trust cloud lab ($0 Stage 0; ~$12/mo Stage 1 + teardown)."
type: elective
elective: clouds-against-humanity
cost: "$0 Stage 0 | ~$12/mo Stage 1 (DigitalOcean)"
hardware_tier: "paid-optional"
lanes: "appsec,soc"
unlock: "After Core Stage 02_foundations (Cloud IAM) or 06_defend-ci"
---

# Elective: Clouds Against Humanity (Zero-Trust DevSecOps)

One job: experience real IaC, GitOps, centralized secrets, and Zero-Trust networking (zero open public inbound ports) with explicit billing guardrails and teardown proof.

> **BILLING & TEARDOWN WARNING**
> - **Stage 0 = `$0`:** Reading `docs/wiki/`, building `OWASP Threat Dragon` threat models, mock-provider IaC checks, and defining VPC + default-deny firewall rules.
> - **Stage 1 = `~$12/month` (PAID):** Provisioning two DigitalOcean droplets + a `Twingate` connector (`~$13–$34/mo` equivalent on GCP once free trial credits expire). **Do not start Stage 1 without setting cloud billing alerts and budgeting for immediate teardown (`tofu destroy`).**

- **Upstream Repo:** https://github.com/ChiefGyk3D/Clouds-Against-Humanity (Apache-2.0, launched Oct 10, 2026; check `docs/wiki/` and `docs/cost.md` for current pricing).
- **Unlock Gate:** After **`02_foundations`** (Cloud IAM & networking baseline) or post-**`06_defend-ci`** as a DevSecOps extension. Assumes help-desk/router/Linux comfort.

## Inputs
- Reference (every run): `../../STATUS.md`
- Reference (every run): `../../_shared/ROE.md`
- Source audit (only if needed): `../../_archive/external-repo-references/clouds-against-humanity-and-electives-audit.md`

Do NOT load: unrelated core stages or other electives.

## Process
1. **Stage 0 (`$0` — architecture & threat model):** Read `docs/wiki/` and `docs/cost.md` upstream. Build an **`OWASP Threat Dragon`** model showing why `Twingate` Zero-Trust replaces public SSH, bastion hosts, and traditional VPNs. Write your mock-provider **`OpenTofu`** plan + VPC default-deny firewall design.
2. **Optional Stage 1 (`~$12/mo` — explicit opt-in only):** Confirm billing budget alerts are active **before** creating any droplet. Wire **`Spacelift`** (GitOps CI/CD), **`Doppler`** (centralized secrets — never commit secrets!), and **`Twingate`** connector (zero open public inbound ports).
3. **Teardown & Failure Log (mandatory if Stage 1 ran):** Run `tofu destroy`, verify **0 remaining billable resources** in the cloud console, and write a date-stamped cost + *"decisions that were wrong the first time"* `Lessons learned` log.

## Outputs
- `zero-trust-threat-model.md` (or exported Threat Dragon JSON) → `output/`
- `cost-and-lessons-log.md` (incl. `tofu destroy` verification timestamp if Stage 1 ran) → `output/`
- `check.md` → `./check.md`

## Check
Human billing + safety gate: verify **zero secrets** in Git, confirm whether you stopped at Stage 0 (`$0`) or completed Stage 1 with **`tofu destroy` proof + zero orphaned droplets/volumes**. Write `pass` / `fail: <why>` in `check.md`, then **return to core**: clear `active_elective` and restore `paused_core_stage` in [STATUS.md](../../STATUS.md).
