# Cybersecurity Guided Learning — GitHub Pages Explorer

This directory serves the zero-backend interactive curriculum explorer (`index.html`) deployed via GitHub Pages (`.github/workflows/pages.yml`, all Actions SHA-pinned).

- **Live explorer file:** `index.html` (rebuilt by `python3 -I _tools/build_site.py` from `stages/`, `electives/`, and `_shared/`).
- **Jekyll opt-out:** `.nojekyll` ensures GitHub Pages serves `index.html` verbatim.
- **Course overview:** [../README.md](../README.md)
- **Contributing guide:** [../CONTRIBUTING.md](../CONTRIBUTING.md)
- **Enable on a fork:** **Settings → Pages → Source: GitHub Actions**.
