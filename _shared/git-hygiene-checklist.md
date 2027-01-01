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
- [ ] Run `python3 -I _tools/links.py` before pushing structural edits.
