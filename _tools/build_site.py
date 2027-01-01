#!/usr/bin/env python3
"""Build a zero-backend static GitHub Pages explorer from workspace Markdown.

Usage:
    python3 -I _tools/build_site.py

Reads directly from stages/*/CONTEXT.md, electives/*/CONTEXT.md,
_shared/tool-crosswalk.md, _shared/pacing-matrix.md, and _shared/ROE.md
using Python standard library only. Outputs docs/index.html + docs/.nojekyll.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "docs"

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?", re.S)
KV_RE = re.compile(r"^([a-zA-Z0-9_-]+):\s*(.*)$", re.M)
HOURS_RE = re.compile(r"Fast\s+(\d+)h\s*\|\s*Std\s+(\d+)h\s*\|\s*Slow\s+(\d+)h", re.I)


def split_frontmatter(text: str) -> tuple[dict[str, str], str]:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}, text
    raw_meta, body = m.group(1), text[m.end():]
    meta: dict[str, str] = {}
    for km in KV_RE.finditer(raw_meta):
        key = km.group(1).strip()
        val = km.group(2).strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
            if val[0] == '"':
                try:
                    val = json.loads(val)
                except ValueError:
                    val = val[1:-1]
            else:
                val = val[1:-1]
        meta[key] = val
    return meta, body


def md_inline_to_text(s: str) -> str:
    """Strip markdown markers for plain search/summary fields."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"[`*_]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def extract_sections(body: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    current = "_intro"
    buf: list[str] = []
    for line in body.splitlines():
        hm = re.match(r"^##\s+(.+?)\s*$", line)
        if hm:
            sections[current] = "\n".join(buf).strip()
            current = hm.group(1).strip().lower()
            buf = []
        else:
            buf.append(line)
    sections[current] = "\n".join(buf).strip()
    return sections


def parse_hours(raw: str) -> dict[str, int]:
    m = HOURS_RE.search(raw)
    if not m:
        return {"fast-14w": 0, "standard-24w": 0, "slow-34w": 0}
    return {
        "fast-14w": int(m.group(1)),
        "standard-24w": int(m.group(2)),
        "slow-34w": int(m.group(3)),
    }


def extract_one_job(intro: str) -> str:
    for line in intro.splitlines():
        s = line.strip()
        if s.startswith("One job:"):
            txt = md_inline_to_text(s[len("One job:"):].strip())
            return txt[:1].upper() + txt[1:] if txt else ""
    for line in intro.splitlines():
        s = line.strip()
        if s and not s.startswith("#") and not s.startswith(">"):
            txt = md_inline_to_text(s)
            return txt[:1].upper() + txt[1:] if txt else ""
    return ""


def parse_markdown_table(text: str) -> list[list[str]]:
    rows: list[list[str]] = []
    for line in text.splitlines():
        s = line.strip()
        if not (s.startswith("|") and s.endswith("|")):
            continue
        cells = [c.strip() for c in s[1:-1].split("|")]
        if all(re.match(r"^:?-{2,}:?$", c) for c in cells):
            continue
        rows.append(cells)
    return rows[1:] if len(rows) > 1 else []


def load_modules(folder: str, kind: str) -> list[dict]:
    base = ROOT / folder
    items: list[dict] = []
    if not base.is_dir():
        return items
    for ctx in sorted(base.glob("*/CONTEXT.md")):
        rel = ctx.relative_to(ROOT).as_posix()
        raw = ctx.read_text(encoding="utf-8-sig")
        meta, body = split_frontmatter(raw)
        sections = extract_sections(body)
        mod_id = meta.get("stage") or meta.get("elective") or ctx.parent.name
        title_full = meta.get("title") or mod_id
        title_short = title_full.split("—", 1)[1].strip() if "—" in title_full else title_full
        lanes_raw = meta.get("lanes", "all")
        lanes = [x.strip() for x in lanes_raw.split(",") if x.strip()]
        items.append({
            "id": mod_id,
            "kind": kind,
            "path": rel,
            "title": title_short,
            "fullTitle": title_full,
            "description": meta.get("description", ""),
            "oneJob": extract_one_job(sections.get("_intro", "")),
            "cost": meta.get("cost", "$0"),
            "hardwareTier": meta.get("hardware_tier", "browser-only"),
            "lanes": lanes,
            "unlock": meta.get("unlock", ""),
            "hoursRaw": meta.get("hours", ""),
            "hours": parse_hours(meta.get("hours", "")),
            "processMd": sections.get("process", "") or sections.get("process (net-new focus)", "") or sections.get("process (pick one module — don't install everything at once!)", ""),
            "outputsMd": sections.get("outputs", ""),
            "checkMd": sections.get("check", ""),
            "inputsMd": sections.get("inputs", ""),
            "rawMd": body.strip(),
        })
    return items


def load_crosswalk() -> dict:
    raw = (ROOT / "_shared/tool-crosswalk.md").read_text(encoding="utf-8-sig")
    _, body = split_frontmatter(raw)
    sections = extract_sections(body)
    classic_key = next((k for k in sections if "12 classic" in k), "")
    missing_key = next((k for k in sections if "eight missing" in k), "")
    watch_key = next((k for k in sections if "deprecation" in k), "")

    tools: list[dict] = []
    for row in parse_markdown_table(sections.get(classic_key, "")):
        if len(row) < 7:
            continue
        pair_txt = md_inline_to_text(row[4])
        tools.append({
            "num": row[0],
            "group": "classic",
            "category": md_inline_to_text(row[1]),
            "paid": row[2],
            "free": row[3],
            "pairCheck": pair_txt,
            "isMismatch": "mismatch" in pair_txt.lower() or "partial" in pair_txt.lower() or "upstream" in pair_txt.lower(),
            "ram": row[5],
            "learning": row[6],
        })

    for row in parse_markdown_table(sections.get(missing_key, "")):
        if len(row) < 5:
            continue
        tools.append({
            "num": row[0],
            "group": "missing-2027",
            "category": md_inline_to_text(row[1]),
            "paid": row[2],
            "free": row[3],
            "pairCheck": "Missing in viral charts",
            "isMismatch": False,
            "ram": "2027 AI / Supply-Chain Layer",
            "learning": row[4],
        })

    watchlist: list[str] = []
    for line in sections.get(watch_key, "").splitlines():
        s = line.strip()
        if s.startswith("- "):
            watchlist.append(s[2:].strip())

    return {"tools": tools, "watchlist": watchlist}


def load_roe_summary() -> list[str]:
    raw = (ROOT / "_shared/ROE.md").read_text(encoding="utf-8-sig")
    _, body = split_frontmatter(raw)
    out = []
    for line in body.splitlines():
        hm = re.match(r"^##\s+(.+)$", line)
        if hm:
            out.append(hm.group(1).strip())
    return out


def safe_json_for_script(obj: object) -> str:
    """Serialize JSON safely for inline <script type='application/json'>."""
    return (
        json.dumps(obj, ensure_ascii=False)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; script-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'none'; base-uri 'none'; form-action 'none';">
<title>guided-learning // AI + Cybersecurity ($0 Core)</title>
<meta name="description" content="Hardware-honest, $0-core AI + Cybersecurity learning GPS, paid-to-OSS tool crosswalk, and AI-off closed-book check workbench.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='4' fill='%230c0f0e' stroke='%23e8b85b' stroke-width='2'/%3E%3Ctext x='16' y='21' text-anchor='middle' font-family='monospace' font-size='14' font-weight='700' fill='%23e8b85b'%3E%3E_%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root {
    color-scheme: dark;
    --bg: #0c0f0e;
    --bg-elevated: #121715;
    --bg-panel: #171d1b;
    --bg-hover: #1c2421;
    --line: #28322e;
    --line-strong: #3a4742;
    --ink: #dde6e1;
    --ink-muted: #93a69e;
    --ink-dim: #73877f;
    --accent: #e8b85b;
    --accent-ink: #12140d;
    --ok: #68ba8f;
    --ok-soft: rgba(104, 186, 143, 0.14);
    --warn: #e0a94c;
    --warn-soft: rgba(224, 169, 76, 0.14);
    --danger: #e07667;
    --danger-soft: rgba(224, 118, 103, 0.14);
    --info: #7ab3cf;
    --info-soft: rgba(122, 179, 207, 0.14);
    --font-sans: "Archivo", ui-sans-serif, system-ui, -apple-system, sans-serif;
    --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
    --radius: 3px;
    --max-w: 1180px;
    --ease: cubic-bezier(0.22, 1, 0.36, 1);
    accent-color: var(--accent);
    scrollbar-color: #3a4742 #0c0f0e;
  }

  @supports not (scrollbar-color: auto) {
    ::-webkit-scrollbar { width: 10px; height: 10px; }
    ::-webkit-scrollbar-track { background: var(--bg); }
    ::-webkit-scrollbar-thumb { background: var(--line-strong); border-radius: 2px; }
  }

  *, *::before, *::after { box-sizing: border-box; }

  ::selection {
    background: var(--accent);
    color: var(--accent-ink);
  }

  html {
    background: var(--bg);
    color: var(--ink);
    font-family: var(--font-sans);
    font-size: 16px;
    line-height: 1.55;
    -webkit-font-smoothing: antialiased;
  }

  body {
    margin: 0;
    min-height: 100svh;
    display: flex;
    flex-direction: column;
    background:
      linear-gradient(to bottom, rgba(232, 184, 91, 0.03), transparent 220px),
      var(--bg);
    background-attachment: fixed;
  }

  /* Subtle CRT scanline texture kept barely perceptible */
  body::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    background-image: repeating-linear-gradient(
      to bottom,
      transparent 0px,
      transparent 3px,
      rgba(255, 255, 255, 0.012) 4px
    );
    z-index: 0;
  }

  a {
    color: var(--accent);
    text-underline-offset: 3px;
    text-decoration-thickness: 1px;
  }
  a:hover { color: #f4cc7d; }

  button, input, select, textarea {
    font: inherit;
    color: inherit;
  }

  :focus-visible {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
  }

  .wrap {
    position: relative;
    z-index: 1;
    width: 100%;
    max-width: var(--max-w);
    margin: 0 auto;
    padding: 0 20px;
  }

  /* Top Console Bar */
  .topbar {
    position: sticky;
    top: 0;
    z-index: 20;
    background: rgba(12, 15, 14, 0.94);
    border-bottom: 1px solid var(--line);
    backdrop-filter: blur(8px);
  }
  .topbar-inner {
    display: flex;
    align-items: center;
    gap: 20px;
    min-height: 58px;
    justify-content: space-between;
  }
  .brand {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    font-weight: 700;
    font-size: 0.98rem;
    letter-spacing: -0.02em;
    color: var(--ink);
    text-decoration: none;
    white-space: nowrap;
  }
  .brand-mark {
    display: inline-grid;
    place-items: center;
    width: 24px;
    height: 24px;
    border: 1px solid var(--accent);
    color: var(--accent);
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 600;
    border-radius: var(--radius);
  }

  .tablist {
    display: flex;
    align-items: stretch;
    gap: 4px;
    overflow-x: auto;
    scrollbar-width: none;
  }
  .tablist::-webkit-scrollbar { display: none; }

  .tab-btn {
    position: relative;
    flex: none;
    background: transparent;
    border: 0;
    padding: 18px 14px;
    font-size: 0.88rem;
    font-weight: 500;
    color: var(--ink-muted);
    cursor: pointer;
    white-space: nowrap;
    transition: color 150ms var(--ease);
  }
  .tab-btn:hover { color: var(--ink); }
  .tab-btn[aria-selected="true"] {
    color: var(--ink);
  }
  .tab-btn[aria-selected="true"]::after {
    content: "";
    position: absolute;
    inset: auto 10px 0 10px;
    border-block-end: 2px solid var(--accent);
  }

  .top-actions {
    display: flex;
    align-items: center;
    gap: 10px;
    flex: none;
  }

  .btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 7px 12px;
    border-radius: var(--radius);
    border: 1px solid var(--line-strong);
    background: var(--bg-elevated);
    color: var(--ink);
    font-size: 0.82rem;
    font-weight: 500;
    cursor: pointer;
    transition: border-color 150ms var(--ease), background 150ms var(--ease), color 150ms var(--ease);
    white-space: nowrap;
  }
  .btn:hover {
    border-color: var(--accent);
    background: var(--bg-hover);
  }
  .btn-primary {
    background: var(--accent);
    border-color: var(--accent);
    color: var(--accent-ink);
    font-weight: 600;
  }
  .btn-primary:hover {
    background: #f2c76e;
    border-color: #f2c76e;
    color: var(--accent-ink);
  }
  .btn-ghost {
    border-color: transparent;
    background: transparent;
    color: var(--ink-muted);
  }
  .btn-ghost:hover {
    color: var(--ink);
    border-color: var(--line);
    background: var(--bg-elevated);
  }

  /* Header Thesis Band */
  .hero {
    padding: 40px 0 28px;
    border-bottom: 1px solid var(--line);
  }
  .hero h1 {
    margin: 0 0 12px;
    font-size: clamp(1.75rem, 3.6vw, 2.5rem);
    line-height: 1.12;
    letter-spacing: -0.03em;
    font-weight: 700;
    max-width: 24ch;
    text-wrap: balance;
  }
  .hero-lead {
    margin: 0;
    color: var(--ink-muted);
    max-width: 66ch;
    font-size: 0.98rem;
  }
  .hero-meta {
    margin-top: 20px;
    display: flex;
    flex-wrap: wrap;
    gap: 10px 24px;
    font-family: var(--font-mono);
    font-size: 0.78rem;
    color: var(--ink-muted);
    font-variant-numeric: tabular-nums;
  }
  .hero-meta span strong {
    color: var(--ink);
    font-weight: 500;
  }

  /* Main */
  main {
    flex: 1;
    padding: 28px 0 64px;
  }

  .panel-inner {
    /* Styling wrapper inside [role="tabpanel"] so hidden="until-found" never leaves strips */
    display: block;
  }

  /* Controls Row */
  .controls {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr)) minmax(200px, 1.4fr);
    gap: 12px;
    padding: 16px;
    background: var(--bg-elevated);
    border: 1px solid var(--line);
    border-radius: var(--radius);
    margin-bottom: 24px;
  }
  .field {
    display: flex;
    flex-direction: column;
    gap: 5px;
  }
  .field label {
    font-size: 0.74rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--ink-muted);
    font-weight: 600;
  }
  .field select,
  .field input[type="search"] {
    height: 36px;
    padding: 0 10px;
    border-radius: var(--radius);
    border: 1px solid var(--line-strong);
    background: var(--bg);
    color: var(--ink);
    font-size: 0.86rem;
  }
  .field select:hover,
  .field input[type="search"]:hover {
    border-color: var(--ink-dim);
  }
  .field input::placeholder { color: var(--ink-dim); }

  /* Progress Strip */
  .progress-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    margin-bottom: 14px;
    font-size: 0.84rem;
    color: var(--ink-muted);
    font-variant-numeric: tabular-nums;
  }
  .progress-bar-wrap {
    flex: 1;
    max-width: 280px;
    height: 6px;
    background: var(--bg-panel);
    border: 1px solid var(--line);
    border-radius: 1px;
    overflow: hidden;
  }
  .progress-bar-fill {
    height: 100%;
    background: var(--ok);
    width: 0%;
    transition: width 220ms var(--ease);
  }

  .section-head {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 12px;
    margin: 32px 0 10px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--line-strong);
  }
  .section-head:first-of-type { margin-top: 8px; }
  .section-head h2 {
    margin: 0;
    font-size: 1.05rem;
    letter-spacing: -0.015em;
    font-weight: 600;
  }
  .section-head .meta {
    font-family: var(--font-mono);
    font-size: 0.76rem;
    color: var(--ink-muted);
    font-variant-numeric: tabular-nums;
  }

  /* Curriculum Ledger */
  .ledger {
    border-bottom: 1px solid var(--line);
  }
  .ledger-row {
    display: grid;
    grid-template-columns: 28px 138px minmax(0, 1fr) auto auto auto;
    align-items: center;
    gap: 14px;
    padding: 14px 10px;
    border-top: 1px solid var(--line);
    transition: background 140ms var(--ease);
  }
  .ledger-row:hover { background: var(--bg-elevated); }
  .ledger-row.is-done {
    background: rgba(104, 186, 143, 0.045);
  }
  .ledger-check {
    width: 17px;
    height: 17px;
    cursor: pointer;
    margin: 0;
  }
  .ledger-id {
    font-family: var(--font-mono);
    font-size: 0.8rem;
    color: var(--accent);
    white-space: nowrap;
  }
  .ledger-main {
    min-width: 0;
  }
  .ledger-title {
    font-weight: 600;
    font-size: 0.94rem;
    color: var(--ink);
    display: block;
  }
  .ledger-desc {
    font-size: 0.84rem;
    color: var(--ink-muted);
    margin: 2px 0 0;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }
  .ledger-hours {
    font-family: var(--font-mono);
    font-size: 0.8rem;
    color: var(--ink-muted);
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
    min-width: 44px;
    text-align: right;
  }

  /* Badges — crisp monochrome/semantic, shape + text (never color alone) */
  .badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 2px 8px;
    border-radius: 2px;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    line-height: 1.5;
    border: 1px solid var(--line-strong);
    white-space: nowrap;
  }
  .badge-browser { color: var(--ok); background: var(--ok-soft); border-color: rgba(104, 186, 143, 0.35); }
  .badge-laptop { color: var(--info); background: var(--info-soft); border-color: rgba(122, 179, 207, 0.35); }
  .badge-homelab { color: var(--warn); background: var(--warn-soft); border-color: rgba(224, 169, 76, 0.35); }
  .badge-paid { color: var(--danger); background: var(--danger-soft); border-color: rgba(224, 118, 103, 0.38); }
  .badge-neutral { color: var(--ink-muted); background: var(--bg-panel); border-color: var(--line); }

  .empty-state {
    padding: 36px 20px;
    text-align: center;
    border: 1px dashed var(--line-strong);
    border-radius: var(--radius);
    color: var(--ink-muted);
    font-size: 0.9rem;
  }
  .empty-state button { margin-top: 12px; }

  /* Crosswalk Table */
  .table-toolbar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 16px;
  }
  .chip-group {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }
  .chip {
    background: var(--bg-elevated);
    border: 1px solid var(--line-strong);
    color: var(--ink-muted);
    padding: 5px 10px;
    border-radius: 2px;
    font-size: 0.8rem;
    cursor: pointer;
  }
  .chip:hover { color: var(--ink); border-color: var(--ink-dim); }
  .chip[aria-pressed="true"] {
    color: var(--accent-ink);
    background: var(--accent);
    border-color: var(--accent);
    font-weight: 600;
  }

  .table-scroll {
    overflow-x: auto;
    border: 1px solid var(--line);
    border-radius: var(--radius);
    background: var(--bg-elevated);
  }
  table {
    width: 100%;
    border-collapse: collapse;
    table-layout: fixed;
    min-width: 0;
    font-size: 0.82rem;
  }
  thead {
    background: var(--bg-panel);
    border-bottom: 1px solid var(--line-strong);
  }
  th {
    text-align: left;
    padding: 10px 10px;
    font-family: var(--font-mono);
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--ink-muted);
    font-weight: 600;
  }
  td {
    padding: 11px 10px;
    border-top: 1px solid var(--line);
    vertical-align: top;
    color: var(--ink);
    overflow-wrap: break-word;
  }
  td .badge {
    white-space: normal;
    line-height: 1.35;
  }
  tbody tr:hover { background: var(--bg-hover); }
  td code {
    font-family: var(--font-mono);
    font-size: 0.76rem;
    background: var(--bg);
    padding: 1px 4px;
    border-radius: 2px;
    border: 1px solid var(--line);
  }

  .watchlist {
    margin-top: 28px;
    padding: 18px 20px;
    border: 1px solid rgba(224, 118, 103, 0.35);
    background: rgba(224, 118, 103, 0.06);
    border-radius: var(--radius);
  }
  .watchlist h3 {
    margin: 0 0 10px;
    font-size: 0.94rem;
    color: var(--danger);
  }
  .watchlist ul {
    margin: 0;
    padding-left: 18px;
    display: grid;
    gap: 6px;
    font-size: 0.86rem;
    color: var(--ink);
  }

  /* AI-Off Gate Workbench */
  .gate-grid {
    display: grid;
    grid-template-columns: minmax(0, 1.35fr) minmax(290px, 0.95fr);
    gap: 20px;
    align-items: start;
  }
  .surface-box {
    border: 1px solid var(--line);
    background: var(--bg-elevated);
    border-radius: var(--radius);
    padding: 20px;
  }
  .surface-box h2, .surface-box h3 {
    margin: 0 0 10px;
    letter-spacing: -0.015em;
  }
  .timer-display {
    font-family: var(--font-mono);
    font-size: clamp(2.4rem, 6vw, 3.6rem);
    font-weight: 600;
    letter-spacing: -0.02em;
    font-variant-numeric: tabular-nums;
    color: var(--accent);
    margin: 14px 0 16px;
  }
  .timer-controls {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 18px;
  }
  .check-prompt {
    padding: 14px;
    background: var(--bg);
    border: 1px solid var(--line-strong);
    border-radius: var(--radius);
    font-size: 0.9rem;
    line-height: 1.6;
    margin-bottom: 16px;
  }
  .note-area {
    width: 100%;
    min-height: 110px;
    padding: 10px 12px;
    background: var(--bg);
    border: 1px solid var(--line-strong);
    border-radius: var(--radius);
    resize: vertical;
    font-family: var(--font-mono);
    font-size: 0.82rem;
    line-height: 1.5;
  }
  pre.status-preview {
    margin: 12px 0;
    padding: 12px;
    background: var(--bg);
    border: 1px solid var(--line-strong);
    border-radius: var(--radius);
    font-family: var(--font-mono);
    font-size: 0.78rem;
    overflow-x: auto;
    color: var(--ok);
    line-height: 1.55;
  }
  .hint-text {
    font-size: 0.82rem;
    color: var(--ink-muted);
    margin: 6px 0 0;
  }

  /* Native Dialog Reader */
  dialog {
    width: min(780px, calc(100vw - 24px));
    max-height: calc(100svh - 32px);
    padding: 0;
    border: 1px solid var(--line-strong);
    border-radius: var(--radius);
    background: var(--bg-elevated);
    color: var(--ink);
  }
  dialog:modal {
    overscroll-behavior: contain;
  }
  dialog::backdrop {
    background: rgba(6, 8, 7, 0.78);
    overflow: hidden;
    overscroll-behavior: contain;
  }
  .dlg-head {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 16px;
    padding: 18px 22px;
    border-bottom: 1px solid var(--line);
    background: var(--bg-panel);
    position: sticky;
    top: 0;
  }
  .dlg-head h1 {
    margin: 0 0 6px;
    font-size: 1.18rem;
    letter-spacing: -0.02em;
  }
  .dlg-badges {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }
  .dlg-body {
    padding: 20px 22px;
    overflow-y: auto;
    font-size: 0.9rem;
    line-height: 1.65;
    max-width: 72ch;
  }
  .dlg-body h3 {
    margin: 22px 0 8px;
    font-size: 0.82rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--accent);
    font-family: var(--font-mono);
  }
  .dlg-body h3:first-child { margin-top: 0; }
  .dlg-body ul, .dlg-body ol {
    margin: 0 0 12px;
    padding-left: 20px;
  }
  .dlg-body li { margin-bottom: 6px; }
  .dlg-body code {
    font-family: var(--font-mono);
    font-size: 0.82rem;
    background: var(--bg);
    border: 1px solid var(--line);
    padding: 1px 4px;
    border-radius: 2px;
  }
  .dlg-body blockquote {
    margin: 12px 0;
    padding: 10px 14px;
    border: 1px solid rgba(224, 169, 76, 0.35);
    background: var(--warn-soft);
    border-radius: var(--radius);
    font-size: 0.86rem;
  }
  .dlg-foot {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    padding: 14px 22px;
    border-top: 1px solid var(--line);
    background: var(--bg-panel);
  }

  /* Toast */
  .toast {
    position: fixed;
    bottom: 20px;
    right: 20px;
    z-index: 40;
    padding: 10px 14px;
    background: var(--bg-panel);
    border: 1px solid var(--accent);
    color: var(--ink);
    font-family: var(--font-mono);
    font-size: 0.8rem;
    border-radius: var(--radius);
    opacity: 0;
    pointer-events: none;
    transform: translateY(6px);
    transition: opacity 160ms var(--ease), transform 160ms var(--ease);
  }
  .toast.is-visible {
    opacity: 1;
    transform: translateY(0);
  }

  /* Footer */
  footer {
    position: relative;
    z-index: 1;
    border-top: 1px solid var(--line);
    padding: 20px 0 32px;
    color: var(--ink-dim);
    font-size: 0.8rem;
  }
  .footer-inner {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 12px;
  }

  @media (max-width: 960px) {
    table { table-layout: auto; min-width: 780px; }
  }
  @media (max-width: 900px) {
    .controls { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .gate-grid { grid-template-columns: 1fr; }
    .ledger-row {
      grid-template-columns: 24px minmax(0, 1fr) auto;
      gap: 10px;
    }
    .ledger-id { grid-column: 2; font-size: 0.75rem; }
    .ledger-main { grid-column: 2; }
    .ledger-hours { display: none; }
    .ledger-tier { grid-column: 2; justify-self: start; }
    .ledger-open { grid-column: 3; grid-row: 1 / span 3; align-self: center; }
  }
  @media (max-width: 640px) {
    .topbar-inner { gap: 8px; }
    .tab-btn { padding: 14px 9px; font-size: 0.82rem; }
    .top-actions { display: none; }
    .controls { grid-template-columns: 1fr; }
    .brand-label { display: none; }
  }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { transition-duration: 0.01ms !important; }
  }
  @media (forced-colors: active) {
    .tab-btn[aria-selected="true"]::after { border-block-end-color: Highlight; }
    .badge, .btn, dialog { border-color: CanvasText; }
  }
</style>
</head>
<body>

<header class="topbar">
  <div class="wrap topbar-inner">
    <a class="brand" href="#curriculum">
      <span class="brand-mark" aria-hidden="true">&gt;_</span>
      <span class="brand-label">guided-learning</span>
    </a>

    <div class="tablist" role="tablist" aria-label="Workspace views">
      <button type="button" class="tab-btn" role="tab" id="tab-curriculum" aria-selected="true" data-panel="panel-curriculum">Curriculum</button>
      <button type="button" class="tab-btn" role="tab" id="tab-crosswalk" aria-selected="false" data-panel="panel-crosswalk">Tool Crosswalk</button>
      <button type="button" class="tab-btn" role="tab" id="tab-gate" aria-selected="false" data-panel="panel-gate">AI-Off Gate</button>
    </div>

    <div class="top-actions">
      <button type="button" class="btn" id="jump-export">Export STATUS.md</button>
    </div>
  </div>
</header>

<section class="hero">
  <div class="wrap">
    <h1>$0-core AI + Cybersecurity GPS</h1>
    <p class="hero-lead">
      Hardware-honest learning paths, verified Paid&nbsp;&harr;&nbsp;OSS&nbsp;&harr;&nbsp;$0 tool mappings, and closed-book <code>check.md</code> gates &mdash; compiled directly from the Markdown repository with zero backend and zero paywalls in the core spine.
    </p>
    <div class="hero-meta" id="hero-meta">
      <span>CORE: <strong>8 stages &middot; $0</strong></span>
      <span>ELECTIVES: <strong id="meta-electives">4 optional</strong></span>
      <span>TOOLS MAPPED: <strong id="meta-tools">20 categories</strong></span>
      <span>BUILD: <strong>Jan 2027 &middot; local-first</strong></span>
    </div>
  </div>
</section>

<main class="wrap">
  <!-- PANEL 1: CURRICULUM -->
  <div role="tabpanel" id="panel-curriculum" aria-labelledby="tab-curriculum" tabindex="0">
    <div class="panel-inner">
      <div class="controls" aria-label="Filter curriculum">
        <div class="field">
          <label for="filter-track">Track</label>
          <select id="filter-track">
            <option value="fast-14w">fast-14w (140h · Devs)</option>
            <option value="standard-24w" selected>standard-24w (192h)</option>
            <option value="slow-34w">slow-34w (220h · Zero-code)</option>
          </select>
        </div>
        <div class="field">
          <label for="filter-hw">Hardware Tier</label>
          <select id="filter-hw">
            <option value="all">All hardware tiers</option>
            <option value="browser-only">Browser-only ($0 / Chromebook)</option>
            <option value="laptop-8gb">Laptop 8 GB (Python / light Docker)</option>
            <option value="homelab-16gb">Homelab 16–32 GB (VMs / SIEM)</option>
            <option value="paid-optional">Paid optional (explicit billing)</option>
          </select>
        </div>
        <div class="field">
          <label for="filter-lane">Role Lane</label>
          <select id="filter-lane">
            <option value="all">All lanes</option>
            <option value="appsec">AppSec / AI Product Sec</option>
            <option value="red-team">AI Red Team / Offensive</option>
            <option value="soc">Defensive / SOC / DFIR</option>
            <option value="grc">GRC / AI Governance</option>
          </select>
        </div>
        <div class="field">
          <label for="filter-search">Search stages &amp; labs</label>
          <input type="search" id="filter-search" placeholder="e.g. MCP, Promptfoo, Wazuh, CVE-2026...">
        </div>
      </div>

      <div class="progress-row">
        <span id="progress-label">Core progress: 0 / 8 stages passed</span>
        <div class="progress-bar-wrap" aria-hidden="true">
          <div class="progress-bar-fill" id="progress-fill"></div>
        </div>
      </div>

      <div class="section-head">
        <h2>Core Pipeline ($0)</h2>
        <span class="meta" id="core-hours-meta">192h total</span>
      </div>
      <div class="ledger" id="core-ledger"></div>

      <div class="section-head">
        <h2>Optional Side Branches</h2>
        <span class="meta">Unlock &amp; cost gated</span>
      </div>
      <div class="ledger" id="electives-ledger"></div>
    </div>
  </div>

  <!-- PANEL 2: TOOL CROSSWALK -->
  <div role="tabpanel" id="panel-crosswalk" aria-labelledby="tab-crosswalk" hidden="until-found">
    <div class="panel-inner">
      <div class="table-toolbar">
        <div class="chip-group" role="group" aria-label="Tool categories">
          <button type="button" class="chip" data-tool-filter="all" aria-pressed="true">All 20</button>
          <button type="button" class="chip" data-tool-filter="classic" aria-pressed="false">12 Classic Evaluated</button>
          <button type="button" class="chip" data-tool-filter="missing-2027" aria-pressed="false">8 Missing 2027</button>
          <button type="button" class="chip" data-tool-filter="mismatch" aria-pressed="false">Layer Mismatches</button>
        </div>
        <div class="field" style="min-width: 240px;">
          <label for="tool-search" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);">Search tools</label>
          <input type="search" id="tool-search" placeholder="Filter tool, license, CVE...">
        </div>
      </div>

      <div class="table-scroll">
        <table>
          <colgroup>
            <col style="width: 4%;">
            <col style="width: 12%;">
            <col style="width: 20%;">
            <col style="width: 21%;">
            <col style="width: 11%;">
            <col style="width: 13%;">
            <col style="width: 19%;">
          </colgroup>
          <thead>
            <tr>
              <th>#</th>
              <th>Category</th>
              <th>Paid Enterprise</th>
              <th>Free / OSS Reality</th>
              <th>Pair Check</th>
              <th>RAM / Layer</th>
              <th>$0 Learning Substitute</th>
            </tr>
          </thead>
          <tbody id="tool-tbody"></tbody>
        </table>
      </div>

      <div class="watchlist" id="watchlist-box">
        <h3>Deprecation &amp; Paywall Watchlist (Verified Jan 2027)</h3>
        <ul id="watchlist-list"></ul>
      </div>
    </div>
  </div>

  <!-- PANEL 3: AI-OFF GATE WORKBENCH -->
  <div role="tabpanel" id="panel-gate" aria-labelledby="tab-gate" hidden="until-found">
    <div class="panel-inner">
      <div class="gate-grid">
        <section class="surface-box" aria-labelledby="gate-heading">
          <h2 id="gate-heading">Closed-Book AI-Off Check Timer</h2>
          <p class="hint-text">
            Independent studies show AI-assisted worksheets boost practice scores while hurting unaided transfer unless support fades first (<code>arXiv:2612.22620v1</code>). Close AI chat tabs before starting the timer.
          </p>

          <div class="field" style="margin-top: 16px;">
            <label for="gate-module">Target Stage / Elective</label>
            <select id="gate-module"></select>
          </div>

          <div class="timer-display" id="timer-display" aria-live="off">20:00</div>
          <div class="timer-controls">
            <button type="button" class="btn btn-primary" id="timer-start">Start 20m</button>
            <button type="button" class="btn" id="timer-3m">3m Cold Pitch</button>
            <button type="button" class="btn" id="timer-pause">Pause</button>
            <button type="button" class="btn btn-ghost" id="timer-reset">Reset</button>
          </div>

          <div class="check-prompt" id="gate-prompt"></div>

          <div class="field">
            <label for="gate-notes">Closed-book recall / verdict notes (localStorage only)</label>
            <textarea id="gate-notes" class="note-area" placeholder="Write what you explained cold without notes, or fail: <what was still fuzzy>..."></textarea>
          </div>

          <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:12px;">
            <button type="button" class="btn btn-primary" id="gate-mark-pass">Mark pass</button>
            <button type="button" class="btn" id="gate-mark-fail">Mark incomplete</button>
          </div>
        </section>

        <aside class="surface-box" aria-labelledby="export-heading">
          <h3 id="export-heading">Local Progress &rarr; STATUS.md</h3>
          <p class="hint-text">Everything stays inside your browser's <code>localStorage</code>. Copy this YAML snippet straight into your personal branch's <code>STATUS.md</code>.</p>
          <pre class="status-preview" id="status-preview"></pre>
          <div style="display:flex;flex-wrap:wrap;gap:8px;">
            <button type="button" class="btn btn-primary" id="copy-status">Copy STATUS.md</button>
            <button type="button" class="btn" id="reset-progress">Reset local progress</button>
          </div>
          <h3 style="margin-top:24px;">ROE Guardrails</h3>
          <ul style="margin:0;padding-left:18px;font-size:0.84rem;color:var(--ink-muted);" id="roe-list"></ul>
        </aside>
      </div>
    </div>
  </div>
</main>

<dialog id="detail-dialog" aria-labelledby="dlg-title">
  <div class="dlg-head">
    <div>
      <h1 id="dlg-title">Stage details</h1>
      <div class="dlg-badges" id="dlg-badges"></div>
    </div>
    <form method="dialog">
      <button type="submit" class="btn" aria-label="Close dialog">Close</button>
    </form>
  </div>
  <div class="dlg-body" id="dlg-body"></div>
  <div class="dlg-foot">
    <span class="hint-text" id="dlg-path" style="font-family:var(--font-mono);margin:0;"></span>
    <div style="display:flex;gap:8px;">
      <button type="button" class="btn" id="dlg-toggle-done">Mark pass</button>
      <button type="button" class="btn btn-primary" id="dlg-open-gate">Open AI-Off Gate</button>
    </div>
  </div>
</dialog>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<footer>
  <div class="wrap footer-inner">
    <span>Built from <code>_tools/build_site.py</code> &middot; zero backend &middot; CC BY 4.0 prose / MIT starter code</span>
    <span>Source: <a href="https://github.com/poferraz/guided-learning" target="_blank" rel="noopener noreferrer">poferraz/guided-learning</a> &middot; authorized labs only</span>
  </div>
</footer>

<script id="site-data" type="application/json">__SITE_DATA__</script>
<script>
(() => {
  "use strict";

  const DATA = JSON.parse(document.getElementById("site-data").textContent);
  const STORAGE_KEY = "guided_learning_state_v1";

  const defaultState = {
    track: "standard-24w",
    hw: "all",
    lane: "all",
    passed: {},
    notes: {}
  };

  let state = loadState();
  let activeModuleId = DATA.stages[0]?.id || "";
  let toolFilter = "all";
  let timerSeconds = 20 * 60;
  let timerHandle = null;

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return structuredClone(defaultState);
      const parsed = JSON.parse(raw);
      return { ...structuredClone(defaultState), ...parsed, passed: parsed.passed || {}, notes: parsed.notes || {} };
    } catch {
      return structuredClone(defaultState);
    }
  }

  function saveState() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch {}
    renderProgress();
    renderStatusPreview();
  }

  function showToast(msg) {
    const el = document.getElementById("toast");
    el.textContent = msg;
    el.classList.add("is-visible");
    clearTimeout(showToast._t);
    showToast._t = setTimeout(() => el.classList.remove("is-visible"), 2200);
  }

  /* Strict HTML escaping before formatting safe inline markdown */
  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function safeUrl(raw) {
    try {
      const u = new URL(raw);
      return (u.protocol === "https:" || u.protocol === "http:") ? u.href : "#";
    } catch {
      return "#";
    }
  }

  function formatInlineMd(raw, basePath = "README.md") {
    let s = esc(String(raw ?? "").replace(/\\\$/g, "$"));
    // Code spans first (stash placeholders)
    const codes = [];
    s = s.replace(/`([^`]+)`/g, (_, c) => {
      codes.push(`<code>${c}</code>`);
      return `\u0000C${codes.length - 1}\u0000`;
    });
    // External Markdown links [label](https://...)
    s = s.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g, (_, label, url) =>
      `<a href="${safeUrl(url.replace(/&amp;/g, "&"))}" target="_blank" rel="noopener noreferrer">${label}</a>`
    );
    // Relative repo Markdown links [label](../path/file.md) resolved against current file path
    const baseUrl = `https://github.com/poferraz/guided-learning/blob/main/${basePath}`;
    s = s.replace(/\[([^\]]+)\]\(((?:\.\.?\/|stages\/|electives\/|_shared\/)[^)\s]+)\)/g, (_, label, rel) => {
      let resolved = baseUrl;
      try { resolved = new URL(rel.replace(/&amp;/g, "&"), baseUrl).href; } catch {}
      return `<a href="${safeUrl(resolved)}" target="_blank" rel="noopener noreferrer">${label}</a>`;
    });
    // Bare https:// URLs not already inside quotes
    s = s.replace(/(^|[\s(>])(https?:\/\/[^\s)<,;]+)/g, (m, pre, url) => {
      const clean = url.replace(/[.)]+$/, "");
      const trail = url.slice(clean.length);
      return `${pre}<a href="${safeUrl(clean.replace(/&amp;/g, "&"))}" target="_blank" rel="noopener noreferrer">${clean}</a>${trail}`;
    });
    // Bold + italic (handle ***x***, **x**, and *x* cleanly)
    s = s.replace(/\*\*\*([^*]+)\*\*\*/g, "<strong><em>$1</em></strong>");
    s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/\*([^*\n]+)\*/g, "<em>$1</em>");
    // Restore code spans
    s = s.replace(/\u0000C(\d+)\u0000/g, (_, i) => codes[Number(i)]);
    return s;
  }

  function formatBlockMd(raw, basePath = "README.md") {
    if (!raw) return "";
    const lines = raw.split(/\r?\n/);
    const out = [];
    let listType = null;

    const closeList = () => {
      if (listType) { out.push(`</${listType}>`); listType = null; }
    };

    for (const line of lines) {
      const t = line.trim();
      if (!t) { closeList(); continue; }
      const ul = t.match(/^[-*]\s+(.+)$/);
      const ol = t.match(/^\d+\.\s+(.+)$/);
      const bq = t.match(/^>\s*(.+)$/);
      if (ul) {
        if (listType !== "ul") { closeList(); out.push("<ul>"); listType = "ul"; }
        out.push(`<li>${formatInlineMd(ul[1], basePath)}</li>`);
      } else if (ol) {
        if (listType !== "ol") { closeList(); out.push("<ol>"); listType = "ol"; }
        out.push(`<li>${formatInlineMd(ol[1], basePath)}</li>`);
      } else if (bq) {
        closeList();
        out.push(`<blockquote>${formatInlineMd(bq[1], basePath)}</blockquote>`);
      } else {
        closeList();
        out.push(`<p>${formatInlineMd(t, basePath)}</p>`);
      }
    }
    closeList();
    return out.join("");
  }

  function hwBadge(tier) {
    const map = {
      "browser-only": ["badge-browser", "Browser-only"],
      "laptop-8gb": ["badge-laptop", "Laptop 8 GB"],
      "homelab-16gb": ["badge-homelab", "Homelab 16 GB+"],
      "paid-optional": ["badge-paid", "Paid optional"]
    };
    const [cls, label] = map[tier] || ["badge-neutral", tier];
    return `<span class="badge ${cls}">${esc(label)}</span>`;
  }

  /* Tab switching with find-in-page sync */
  const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
  const panels = Array.from(document.querySelectorAll('[role="tabpanel"]'));

  function selectTab(tab, focusIt = false) {
    for (const t of tabs) {
      const active = t === tab;
      t.setAttribute("aria-selected", String(active));
      t.tabIndex = active ? 0 : -1;
      const p = document.getElementById(t.dataset.panel);
      if (active) {
        p.removeAttribute("hidden");
        p.setAttribute("tabindex", "0");
      } else {
        p.setAttribute("hidden", "until-found");
        p.removeAttribute("tabindex");
      }
    }
    if (focusIt) tab.focus();
  }

  tabs.forEach((tab, idx) => {
    tab.tabIndex = idx === 0 ? 0 : -1;
    tab.addEventListener("click", () => selectTab(tab));
    tab.addEventListener("keydown", (e) => {
      let next = null;
      if (e.key === "ArrowRight") next = tabs[(idx + 1) % tabs.length];
      if (e.key === "ArrowLeft") next = tabs[(idx - 1 + tabs.length) % tabs.length];
      if (e.key === "Home") next = tabs[0];
      if (e.key === "End") next = tabs[tabs.length - 1];
      if (next) { e.preventDefault(); selectTab(next, true); }
    });
  });

  panels.forEach((panel) => {
    panel.addEventListener("beforematch", () => {
      const owner = tabs.find((t) => t.dataset.panel === panel.id);
      if (owner) selectTab(owner);
    });
  });

  /* Filters */
  const fTrack = document.getElementById("filter-track");
  const fHw = document.getElementById("filter-hw");
  const fLane = document.getElementById("filter-lane");
  const fSearch = document.getElementById("filter-search");

  fTrack.value = state.track;
  fHw.value = state.hw;
  fLane.value = state.lane;

  function matchesModule(m) {
    if (state.hw !== "all" && m.hardwareTier !== state.hw) return false;
    if (state.lane !== "all" && !m.lanes.includes("all") && !m.lanes.includes(state.lane)) return false;
    const q = fSearch.value.trim().toLowerCase();
    if (q) {
      const hay = `${m.id} ${m.title} ${m.description} ${m.oneJob} ${m.rawMd}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  }

  function renderLedger(containerId, items, showHours) {
    const el = document.getElementById(containerId);
    const filtered = items.filter(matchesModule);
    if (!filtered.length) {
      el.innerHTML = `<div class="empty-state">No modules match the active filters.<br><button type="button" class="btn" data-reset-filters>Clear filters</button></div>`;
      el.querySelector("[data-reset-filters]")?.addEventListener("click", () => {
        state.hw = "all"; state.lane = "all"; fHw.value = "all"; fLane.value = "all"; fSearch.value = "";
        saveState(); renderCurriculum();
      });
      return;
    }
    el.innerHTML = filtered.map((m) => {
      const isDone = Boolean(state.passed[m.id]);
      const hrs = showHours && m.hours[state.track] ? `${m.hours[state.track]}h` : m.cost.split("(")[0].trim();
      return `
        <article class="ledger-row ${isDone ? "is-done" : ""}" data-id="${esc(m.id)}">
          <input type="checkbox" class="ledger-check" data-check="${esc(m.id)}" aria-label="Mark ${esc(m.id)} passed" ${isDone ? "checked" : ""}>
          <span class="ledger-id">${esc(m.id)}</span>
          <div class="ledger-main">
            <span class="ledger-title">${esc(m.title)}</span>
            <p class="ledger-desc">${esc(m.oneJob || m.description)}</p>
          </div>
          <span class="ledger-tier">${hwBadge(m.hardwareTier)}</span>
          <span class="ledger-hours">${esc(hrs)}</span>
          <button type="button" class="btn ledger-open" data-open="${esc(m.id)}">Open</button>
        </article>`;
    }).join("");

    el.querySelectorAll("[data-check]").forEach((cb) => {
      cb.addEventListener("change", () => {
        const id = cb.dataset.check;
        if (cb.checked) state.passed[id] = true; else delete state.passed[id];
        saveState(); renderCurriculum();
      });
    });
    el.querySelectorAll("[data-open]").forEach((btn) => {
      btn.addEventListener("click", () => openDetail(btn.dataset.open));
    });
  }

  function renderCurriculum() {
    renderLedger("core-ledger", DATA.stages, true);
    renderLedger("electives-ledger", DATA.electives, false);
    const total = DATA.stages.reduce((acc, s) => acc + (s.hours[state.track] || 0), 0);
    document.getElementById("core-hours-meta").textContent = `${state.track} · ${total}h total`;
    renderProgress();
  }

  function renderProgress() {
    const done = DATA.stages.filter((s) => state.passed[s.id]).length;
    const total = DATA.stages.length;
    const pct = total ? Math.round((done / total) * 100) : 0;
    document.getElementById("progress-label").textContent = `Core progress: ${done} / ${total} stages passed (${pct}%)`;
    document.getElementById("progress-fill").style.width = `${pct}%`;
  }

  [fTrack, fHw, fLane].forEach((sel) => {
    sel.addEventListener("change", () => {
      state.track = fTrack.value;
      state.hw = fHw.value;
      state.lane = fLane.value;
      saveState();
      renderCurriculum();
    });
  });
  fSearch.addEventListener("input", renderCurriculum);

  /* Native Modal Dialog Reader */
  const dlg = document.getElementById("detail-dialog");
  const allModules = [...DATA.stages, ...DATA.electives];

  function findModule(id) {
    return allModules.find((m) => m.id === id);
  }

  function openDetail(id) {
    const m = findModule(id);
    if (!m) return;
    activeModuleId = m.id;
    document.getElementById("dlg-title").textContent = m.fullTitle;
    document.getElementById("dlg-badges").innerHTML = [
      hwBadge(m.hardwareTier),
      `<span class="badge badge-neutral">${esc(m.cost)}</span>`,
      m.hoursRaw ? `<span class="badge badge-neutral">${esc(m.hoursRaw)}</span>` : "",
      m.unlock ? `<span class="badge badge-neutral">Unlock: ${esc(m.unlock)}</span>` : ""
    ].join("");
    document.getElementById("dlg-body").innerHTML = [
      m.oneJob ? `<p><strong>Goal:</strong> ${esc(m.oneJob)}</p>` : "",
      m.processMd ? `<h3>Process</h3>${formatBlockMd(m.processMd, m.path)}` : "",
      m.outputsMd ? `<h3>Outputs</h3>${formatBlockMd(m.outputsMd, m.path)}` : "",
      m.checkMd ? `<h3>AI-Off Check</h3>${formatBlockMd(m.checkMd, m.path)}` : ""
    ].join("");
    document.getElementById("dlg-path").textContent = m.path;
    document.getElementById("dlg-toggle-done").textContent = state.passed[m.id] ? "Unmark pass" : "Mark pass";
    dlg.showModal();
  }

  /* Light-dismiss fallback where closedby is absent */
  if (!("closedBy" in HTMLDialogElement.prototype)) {
    let pressedOut = false;
    const isOut = (e) => {
      const r = dlg.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    dlg.addEventListener("pointerdown", (e) => { pressedOut = isOut(e); });
    dlg.addEventListener("pointerup", (e) => { if (pressedOut && isOut(e)) dlg.close(); });
  } else {
    dlg.setAttribute("closedby", "any");
  }

  document.getElementById("dlg-toggle-done").addEventListener("click", () => {
    if (state.passed[activeModuleId]) delete state.passed[activeModuleId];
    else state.passed[activeModuleId] = true;
    document.getElementById("dlg-toggle-done").textContent = state.passed[activeModuleId] ? "Unmark pass" : "Mark pass";
    saveState();
    renderCurriculum();
    showToast(state.passed[activeModuleId] ? `Marked ${activeModuleId} passed` : `Unmarked ${activeModuleId}`);
  });

  document.getElementById("dlg-open-gate").addEventListener("click", () => {
    dlg.close();
    gateSelect.value = activeModuleId;
    renderGatePrompt();
    selectTab(document.getElementById("tab-gate"));
  });

  /* Tool Crosswalk */
  function renderTools() {
    const q = document.getElementById("tool-search").value.trim().toLowerCase();
    const rows = DATA.crosswalk.tools.filter((t) => {
      if (toolFilter === "classic" && t.group !== "classic") return false;
      if (toolFilter === "missing-2027" && t.group !== "missing-2027") return false;
      if (toolFilter === "mismatch" && !t.isMismatch) return false;
      if (q) {
        const hay = `${t.category} ${t.paid} ${t.free} ${t.pairCheck} ${t.ram} ${t.learning}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
    const tbody = document.getElementById("tool-tbody");
    if (!rows.length) {
      tbody.innerHTML = `<tr><td colspan="7" style="text-align:center;color:var(--ink-muted);padding:24px;">No tools match that filter.</td></tr>`;
      return;
    }
    tbody.innerHTML = rows.map((t) => {
      const pairCls = t.isMismatch ? "badge-paid" : (t.group === "missing-2027" ? "badge-homelab" : "badge-browser");
      return `<tr>
        <td style="font-family:var(--font-mono);color:var(--ink-muted);">${esc(t.num)}</td>
        <td><strong>${esc(t.category)}</strong></td>
        <td>${formatInlineMd(t.paid)}</td>
        <td>${formatInlineMd(t.free)}</td>
        <td><span class="badge ${pairCls}">${esc(t.pairCheck)}</span></td>
        <td>${formatInlineMd(t.ram)}</td>
        <td>${formatInlineMd(t.learning)}</td>
      </tr>`;
    }).join("");
  }

  document.querySelectorAll("[data-tool-filter]").forEach((btn) => {
    btn.addEventListener("click", () => {
      toolFilter = btn.dataset.toolFilter;
      document.querySelectorAll("[data-tool-filter]").forEach((b) =>
        b.setAttribute("aria-pressed", String(b === btn))
      );
      renderTools();
    });
  });
  document.getElementById("tool-search").addEventListener("input", renderTools);
  document.getElementById("watchlist-list").innerHTML =
    DATA.crosswalk.watchlist.map((item) => `<li>${formatInlineMd(item)}</li>`).join("");

  /* AI-Off Gate & Timer */
  const gateSelect = document.getElementById("gate-module");
  const gateNotes = document.getElementById("gate-notes");
  const timerEl = document.getElementById("timer-display");

  gateSelect.innerHTML = allModules.map((m) =>
    `<option value="${esc(m.id)}">${esc(m.kind === "stage" ? "Stage" : "Elective")}: ${esc(m.id)} — ${esc(m.title)}</option>`
  ).join("");

  function renderGatePrompt() {
    const m = findModule(gateSelect.value);
    if (!m) return;
    document.getElementById("gate-prompt").innerHTML = m.checkMd
      ? formatBlockMd(m.checkMd, m.path)
      : "<p>Explain this module's core trade-off cold without notes.</p>";
    gateNotes.value = state.notes[m.id] || "";
  }

  function updateTimerDisplay() {
    const mm = String(Math.floor(timerSeconds / 60)).padStart(2, "0");
    const ss = String(timerSeconds % 60).padStart(2, "0");
    timerEl.textContent = `${mm}:${ss}`;
  }

  function startTimer(secs) {
    clearInterval(timerHandle);
    if (typeof secs === "number") timerSeconds = secs;
    updateTimerDisplay();
    timerHandle = setInterval(() => {
      if (timerSeconds <= 0) {
        clearInterval(timerHandle);
        timerHandle = null;
        showToast("Time up — write pass or fail: <why> honestly.");
        return;
      }
      timerSeconds -= 1;
      updateTimerDisplay();
    }, 1000);
  }

  gateSelect.addEventListener("change", renderGatePrompt);
  gateNotes.addEventListener("input", () => {
    state.notes[gateSelect.value] = gateNotes.value;
    saveState();
  });
  document.getElementById("timer-start").addEventListener("click", () => startTimer(20 * 60));
  document.getElementById("timer-3m").addEventListener("click", () => startTimer(3 * 60));
  document.getElementById("timer-pause").addEventListener("click", () => { clearInterval(timerHandle); timerHandle = null; });
  document.getElementById("timer-reset").addEventListener("click", () => { clearInterval(timerHandle); timerHandle = null; timerSeconds = 20 * 60; updateTimerDisplay(); });

  document.getElementById("gate-mark-pass").addEventListener("click", () => {
    state.passed[gateSelect.value] = true;
    saveState(); renderCurriculum();
    showToast(`Marked ${gateSelect.value} passed`);
  });
  document.getElementById("gate-mark-fail").addEventListener("click", () => {
    delete state.passed[gateSelect.value];
    saveState(); renderCurriculum();
    showToast(`Marked ${gateSelect.value} incomplete`);
  });

  function buildStatusYaml() {
    const firstOpenStage = DATA.stages.find((s) => !state.passed[s.id]);
    const passedStages = DATA.stages.filter((s) => state.passed[s.id]);
    const lastPassed = passedStages.length ? passedStages[passedStages.length - 1].id : "null";
    const cur = firstOpenStage ? firstOpenStage.id : "07_launch";
    const nextFile = firstOpenStage ? firstOpenStage.path : "stages/07_launch/CONTEXT.md";
    return [
      "---",
      "branch_role: personal-run",
      `track: ${state.track}`,
      `current_stage: ${cur}`,
      "paused_core_stage: null",
      "active_elective: null",
      "active_log: null",
      `last_completed_check: ${lastPassed}`,
      `next_file: ${nextFile}`,
      "---"
    ].join("\n");
  }

  function renderStatusPreview() {
    document.getElementById("status-preview").textContent = buildStatusYaml();
  }

  document.getElementById("copy-status").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(buildStatusYaml());
      showToast("Copied STATUS.md frontmatter");
    } catch {
      showToast("Clipboard blocked — select text manually");
    }
  });

  document.getElementById("reset-progress").addEventListener("click", () => {
    state.passed = {};
    state.notes = {};
    saveState();
    renderCurriculum();
    renderGatePrompt();
    showToast("Cleared local progress");
  });

  document.getElementById("jump-export").addEventListener("click", () => {
    selectTab(document.getElementById("tab-gate"));
    document.getElementById("export-heading").scrollIntoView({ behavior: "smooth", block: "center" });
  });

  /* Hydrate static counts + ROE */
  document.getElementById("meta-electives").textContent = `${DATA.electives.length} optional`;
  document.getElementById("meta-tools").textContent = `${DATA.crosswalk.tools.length} categories`;
  document.getElementById("roe-list").innerHTML = DATA.roe.map((r) => `<li>${esc(r)}</li>`).join("");

  renderCurriculum();
  renderTools();
  renderGatePrompt();
  renderStatusPreview();
})();
</script>
</body>
</html>
"""


def main() -> None:
    stages = load_modules("stages", "stage")
    electives = load_modules("electives", "elective")
    crosswalk = load_crosswalk()
    roe = load_roe_summary()

    payload = {
        "stages": stages,
        "electives": electives,
        "crosswalk": crosswalk,
        "roe": roe,
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rendered = HTML_TEMPLATE.replace("__SITE_DATA__", safe_json_for_script(payload))
    (OUT_DIR / "index.html").write_text(rendered, encoding="utf-8", newline="\n")
    (OUT_DIR / ".nojekyll").write_text("", encoding="utf-8")

    print(
        f"built docs/index.html: {len(stages)} stages, {len(electives)} electives, "
        f"{len(crosswalk['tools'])} tool rows ({len(rendered.encode('utf-8'))} bytes)"
    )


if __name__ == "__main__":
    main()
