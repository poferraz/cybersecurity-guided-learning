---
type: factory-reference
description: "Verified Paid Enterprise vs. Free OSS vs. $0 Learning Substitute matrix (20 categories, RAM tiers, 2026/2027 caveats)."
---

# Cybersecurity & AI Tool Crosswalk (Paid ↔ OSS ↔ \$0 Learning)

Viral "Top Cybersecurity Tools" infographics routinely mislead beginners in four ways: **(1)** pairing tools from *different* architectural layers (`Sysdig Secure` eBPF runtime vs. `Trivy` static scanner; `Recorded Future` CTI feeds vs. `MISP` sharing platform), **(2)** hiding **16–32 GB RAM** self-hosting costs behind "Free", **(3)** omitting AI-native & supply-chain categories, and **(4)** treating deprecated free tiers as permanent (`Nessus Essentials`, `Snyk Learn`, `LetsDefend`).

> **Hardware Tiers:** `browser-only` (\$0, Chromebook/mobile-safe) · `laptop-8gb` (local Python / light Docker) · `homelab-16gb` (16–32 GB RAM dedicated VM/host) · `paid-optional` (explicit billing warning)

## 1. The 12 Classic Categories (Evaluated Jan 2027)

| # | Category | Paid Enterprise | Free / OSS (License & 2026–27 Reality) | Pair Check | RAM / Disk Reality | Best \$0 Learning Path |
|---:|---|---|---|---|---|---|
| 1 | **SIEM** | **Splunk ES** (Cisco; ingest pricing. *Splunk Free:* 500 MB/day, no alerts/auth) | **Wazuh** (GPLv2, v5.0; SIEM + HIDS/XDR + FIM + CIS compliance) | True Pair | `homelab-16gb` *(8 GB min all-in-one ≤25 agents, 50 GB disk)* | `browser-only`: **KC7 Cyber** (KQL) + Splunk/Sentinel free training |
| 2 | **Endpoint Hunting** | **Falcon Insight XDR** (CrowdStrike commercial EDR/NGAV) | **Velociraptor** (Rapid7, AGPL-3.0; **VQL** DFIR & hunting — *no* blocking NGAV) | Partial | `laptop-8gb` *(2–4 GB lab VM)* | `electives/blue-team-homelab` (clarify EDR vs. DFIR) |
| 3 | **Network Monitoring** | **Corelight** (Commercial Zeek + Suricata + YARA, founded by Zeek creators) | **Zeek** (BSD, **9.0 LTS**; passive protocol logs, Spicy parsers, no GUI) | Upstream / Commercial | `laptop-8gb` offline PCAP (`zeek -r`); `homelab-16gb` live cluster | `zeek -r file.pcap` + Wireshark in Stage `02` |
| 4 | **Vulnerability Scans** | **Nessus Pro** (~ \$4,790/yr). ***Nessus Essentials* (2026 cliff):** 30-day license, **5 IPs**, 30-day delayed plugins, no exports *(free *Plus* for verified students)* | **OpenVAS** (Greenbone Community, GPL/AGPL; unlimited IPs, **no CIS checks**, omits Cisco/Exchange/PAN NVTs reserved for paid Enterprise Feed) | True Pair *(major feed caveats)* | `homelab-16gb` *(8–12 GB RAM, 500 GB appliance spec)* | For AppSec/devs: prefer **`Trivy` / `Semgrep` / `Nuclei`** over heavy network scanners |
| 5 | **Web App Testing** | **Burp Suite Pro** (\$499/yr; required for \$99 `BSCP`). *Burp Community* is free forever (manual proxy) | **ZAP** (*by Checkmarx*; free & OSS; full active scanner + CI automation) | True Pair *(manual vs. DAST)* | `laptop-8gb` *(1–2 GB RAM / CI Docker)* | **Burp Community** (PortSwigger labs) + **ZAP** (CI DAST) |
| 6 | **CSPM** | **Orca Security** (Agentless CNAPP/CSPM + AI-SPM) | **Prowler 5** (Apache-2.0; 2,500+ checks, AWS/Azure/GCP/K8s/M365, MCP server; Cloud \$79/acct) | True Pair | `laptop-8gb` CLI *(2–4 GB local server)* | Follow `flAWS2.cloud` + Stage `02` GCP IAM labs |
| 7 | **Image Scanning** | **Sysdig Secure** (eBPF **runtime** security — real OSS twin is CNCF **`Falco`**) | **Trivy** (Aqua, Apache-2.0; images, IaC, K8s, SBOM, secrets). **Warning: `CVE-2026-33634` (Mar 2026)** hijacked tags → **LiteLLM PyPI backdoor** | **Mismatch!** *(static vs. runtime)* | `laptop-8gb` CLI (`<1 GB`) | SHA-pin **`Trivy`** in CI + pair w/ **`Falco`** for runtime |
| 8 | **Threat Intel** | **Recorded Future** (Mastercard, \$2.65B; commercial CTI **feeds** + Graph) | **MISP** (AGPL-3.0 **TIP**). *Alt:* **OpenCTI** (Apache-2.0 Community, STIX 2.1) | **Mismatch!** *(feeds vs. platform)* | `homelab-16gb` *(idle: MISP 1.65 GiB / OpenCTI 3.39 GiB; prod 8–16 GB)* | `blue-team-homelab` optional (query via read-only MCP!) |
| 9 | **SOAR** | **Cortex XSOAR** (Palo Alto; transitioning to `Cortex AgentiX`) | **Shuffle** (AGPL-3.0; Cloud Free: 2,000 runs/mo, Starter \$24/mo). *Alts:* `Tines Community`, `n8n` | True Pair | `homelab-16gb` *(~4 GB RAM)* | Python + `Google ADK` deterministic tool callbacks |
| 10 | **SSO / Identity** | **Okta** (SaaS workforce, customer & AI-agent IdP) | **Keycloak** (Apache-2.0; OIDC/OAuth 2.0/SAML/LDAP). *Alts:* `Authentik`, `Casdoor` | True Pair | `laptop-8gb` *(~1.25 GB pod base)* | Stage `02`/`03` OAuth 2.1 + MCP token-binding design |
| 11 | **Binary Analysis** | **IDA Pro** (€1,099/yr; Home €365/yr) | **Ghidra** (NSA, Apache-2.0, **12.2**; built-in decompiler + headless scripts) | True Pair | `laptop-8gb` *(4–8 GB JVM)* | **RE lane only** — pair w/ `OpenSecurityTraining2 (Arch1001)` |
| 12 | **LLM Testing** | **Mindgard** (Enterprise ~\$16K+/scope; *also* free web `AI Security Labs`) | **NVIDIA garak** (Apache-2.0; 190+ probe CLI scanner) | True Pair *(scope differs)* | `laptop-8gb` CLI *(needs API/Ollama)* | **`garak`** + **`Promptfoo`/`Inspect AI`** + **`PyRIT`** |

## 2. Eight Missing 2027 AI & Supply-Chain Categories

| # | Category | Paid Enterprise | Top Free / OSS Counterpart(s) | Why It Matters in 2027 |
|---:|---|---|---|---|
| 13 | **Runtime eBPF Security** | Sysdig Secure, Cortex Cloud | **Falco** (CNCF), **Cilium Tetragon**, **Tracee** | Detects runtime syscalls/escapes that static scanners miss. |
| 14 | **Supply Chain, SBOM & Signing** | Chainguard, Endor Labs | **Sigstore / Cosign**, **OpenSSF Scorecard**, **OSV-Scanner** | Direct defense vs. `CVE-2026-33634`, LiteLLM & Axios hijacks. |
| 15 | **SAST & Secrets Scanning** | Semgrep Pro, Checkmarx One | **Semgrep OSS**, **CodeQL** (public repos), **Gitleaks**, **TruffleHog** | Catch vulns in AI-written code (Sonar 2026: 72% daily AI coding). |
| 16 | **Detection-as-Code & BAS** | AttackIQ, Cymulate | **Sigma / Hayabusa / Chainsaw**, **YARA**, **OpenAEV**, **Stratus Red Team** | Verify detections actually fire against simulated TTPs. |
| 17 | **AI Runtime Guardrails** | Model Armor, Check Point (Lakera) | **Meta LlamaFirewall**, **NVIDIA NeMo Guardrails**, **Guardrails AI** | In-path checks (always pair w/ deterministic code outside LLM). |
| 18 | **Agentic Eval Frameworks** | OpenAI Frontier (`Promptfoo`) | **UK AISI `Inspect AI` / `Inspect Cyber`**, **`Microsoft PyRIT`**, **`DeepTeam`** | Vendor-independent evals after OpenAI acquired Promptfoo (Mar 2026). |
| 19 | **MCP Security & Non-Human ID** | WorkOS, Aembit, Okta for AI | **MCP Inspector**, **Obot OSS**, **Casdoor**, **Pipelock** | Directly addresses `OWASP ASI03` & MCP tool poisoning. |
| 20 | **AI Tracing & Observability** | Datadog LLM Obs, LangSmith Pro | **OpenTelemetry GenAI**, **Inspect log viewer** | You cannot detect indirect injection or tool loops without traces. |

## 3. Deprecation & Paywall Watchlist (Do Not Recommend as "Free")

- **`Snyk Learn` (`learn.snyk.io`):** Deprecating permanently **January 15, 2027** — use **OpenSSF `LFD121` / `LFD126`** + **PortSwigger** instead.
- **`Tenable Nessus Essentials`:** No longer 16 IPs forever — now **30 days / 5 IPs / 30-day delayed plugins / no exports**.
- **`LetsDefend`:** Annual plans ended; **new content exclusively on Hack The Box** since Oct 15, 2026 (free Basic = 1h/mo labs).
- **`ISC2 CC` free exam:** Closed May 20, 2026 (\$199 + \$50/yr AMF).
- **`Google AI Studio` Pro API:** Removed from free tier Apr 1, 2026 (`gemini-2.5-pro` deprecated Dec 1, 2026) — verify live Flash quotas at https://aistudio.google.com/docs/rate-limits.
