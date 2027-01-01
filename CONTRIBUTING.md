# Contributing to Guided Learning

Thank you for helping make AI and cybersecurity easier, clearer, and genuinely free to learn.

## Ways to Help (No Code Required)

You do **not** need to be a security engineer or write code to improve this curriculum:

- **Spotted a paywall or dead link?** Open a bug report — keeping core stages `$0` is our #1 promise.
- **Got stuck on a confusing step?** Tell us where the explanation jumped too fast or assumed knowledge we forgot to introduce.
- **Know a better free beginner lab?** Suggest it using the feature request form.

## Local Checks Before Opening a Pull Request

Run these zero-dependency Python 3 commands from the repo root:

```bash
python3 -I _tools/links.py          # checks every relative Markdown link and stage input path
python3 -I _tools/build_site.py     # rebuilds docs/index.html if you edited stages/, electives/, or _shared/
```

Also follow the workspace rules in [AGENTS.md](AGENTS.md) and [_shared/ROE.md](_shared/ROE.md):
- Keep core stages (`00`–`07`) **$0** — put paid options or heavy VM labs in `electives/` with clear cost/hardware badges.
- Keep `main` at a clean Week 0 baseline (do not commit personal `STATUS.md` progress or `study-logs/` entries to `main`).
- Never commit API keys, passwords, raw `.pcap` captures, Bandit flags, or real personal data.
- Never edit `_archive/` or `_handoff/` — those are immutable historical provenance vaults.

## Pull Requests & Commit Format

This repository uses [Conventional Commits](https://www.conventionalcommits.org/) with `release-please` to automate Semantic Versioning and changelogs:

- `feat: ...` — triggers a minor version bump (e.g., new elective or explorer feature)
- `fix: ...` — triggers a patch version bump (e.g., replacing a paywalled or broken lab link)
- `feat!: ...` or `BREAKING CHANGE:` — triggers a major version bump
- `docs:`, `chore:`, `ci:`, `refactor:` — maintenance and wording improvements

## Reporting Issues

Use the structured issue forms under `.github/ISSUE_TEMPLATE/` for bugs and feature requests. For security issues, see [SECURITY.md](SECURITY.md).
