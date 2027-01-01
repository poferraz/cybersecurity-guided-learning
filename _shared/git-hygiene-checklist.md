---
type: factory-checklist
description: "Pre-commit and GitHub security hygiene checklist for public learning forks."
---

# Git Hygiene & Push Protection Checklist

Complete once during `00_setup` (and re-check before publishing portfolio repos):

- [ ] Confirm root `.gitignore` blocks `.env`, `*.pem`, `*.key`, `*credentials*.json`, `*.pcap*`, `*.har`, and `*.dmp`.
- [ ] Create your personal branch off `main` (e.g., `git checkout -b paulo-run`) so `main` stays a clean Week 0 template for forks.
- [ ] On GitHub: **Settings → Code security** → enable **Secret scanning** and **Push protection** (blocks accidental API key pushes).
- [ ] Store API keys in environment variables or untracked `.env` files — never inline in Markdown notes, screenshots, or commit messages.
- [ ] **CI/CD supply-chain hygiene (`CVE-2026-33634` lesson):** pin every third-party GitHub Action to an **immutable 40-character commit SHA** (with version in a trailing comment, never bare `@vX` tags), set top-level `permissions: contents: read`, and never expose publish/cloud secrets to untrusted pull-request runs.
- [ ] Check dependency pins before installing AI gateways/scanners in CI (e.g., March 2026 TeamPCP campaign hijacked `trivy-action` tags → leaked tokens → backdoored `LiteLLM` on PyPI; see https://www.cyber.gc.ca/en/alerts-advisories/aqua-security-security-advisory-av26-283).
- [ ] Run `python3 -I _tools/links.py` before pushing structural edits.
