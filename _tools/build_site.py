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
import shutil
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
<meta name="color-scheme" content="light">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; script-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'none'; base-uri 'none'; form-action 'none';">
<title>Cybersecurity Guided Learning // $0 Core</title>
<meta name="description" content="Free, forkable AI + cybersecurity curriculum. Build, break in safe legal labs, fix, and prove.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16' shape-rendering='crispEdges'%3E%3Crect width='16' height='16' fill='%23ffffff'/%3E%3Crect x='1' y='1' width='14' height='2' fill='%23000000'/%3E%3Crect x='1' y='3' width='2' height='12' fill='%23000000'/%3E%3Crect x='13' y='3' width='2' height='12' fill='%23000000'/%3E%3Crect x='3' y='13' width='10' height='2' fill='%23000000'/%3E%3Crect x='4' y='5' width='2' height='2' fill='%23000000'/%3E%3Crect x='6' y='7' width='2' height='2' fill='%23000000'/%3E%3Crect x='4' y='9' width='2' height='2' fill='%23000000'/%3E%3Crect x='8' y='9' width='4' height='2' fill='%23000000'/%3E%3C/svg%3E">
<style>
  @font-face {
    font-family: "Scada";
    font-style: normal;
    font-weight: 400;
    font-display: swap;
    src: url("fonts/scada-400-latin-ext.woff2") format("woff2");
    unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF;
  }
  @font-face {
    font-family: "Scada";
    font-style: normal;
    font-weight: 400;
    font-display: swap;
    src: url("fonts/scada-400-latin.woff2") format("woff2");
    unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;
  }
  @font-face {
    font-family: "Scada";
    font-style: normal;
    font-weight: 700;
    font-display: swap;
    src: url("fonts/scada-700-latin-ext.woff2") format("woff2");
    unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF;
  }
  @font-face {
    font-family: "Scada";
    font-style: normal;
    font-weight: 700;
    font-display: swap;
    src: url("fonts/scada-700-latin.woff2") format("woff2");
    unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;
  }
  @font-face {
    font-family: "JetBrains Mono";
    font-style: normal;
    font-weight: 400 700;
    font-display: swap;
    src: url("fonts/jetbrains-mono-latin-ext.woff2") format("woff2");
    unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF;
  }
  @font-face {
    font-family: "JetBrains Mono";
    font-style: normal;
    font-weight: 400 700;
    font-display: swap;
    src: url("fonts/jetbrains-mono-latin.woff2") format("woff2");
    unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;
  }

  :root {
    color-scheme: light;
    --paper: #f7f7f7;
    --white: #ffffff;
    --ink: #0a0a0a;
    --ink-soft: #3a3a39;
    --font-display: "Scada", ui-sans-serif, system-ui, sans-serif;
    --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    --border-w: 2px;
    --shadow-win: 4px 4px 0 #0a0a0a;
    --shadow-ctl: 2px 2px 0 #0a0a0a;
    --stipple-25: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='4' height='4' shape-rendering='crispEdges'%3E%3Crect width='4' height='4' fill='%23f7f7f7'/%3E%3Crect x='0' y='0' width='1' height='1' fill='%230a0a0a'/%3E%3Crect x='2' y='2' width='1' height='1' fill='%230a0a0a'/%3E%3C/svg%3E");
    --stipple-12: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='4' height='4' shape-rendering='crispEdges'%3E%3Crect width='4' height='4' fill='%23f7f7f7'/%3E%3Crect x='1' y='1' width='1' height='1' fill='%230a0a0a'/%3E%3C/svg%3E");
    accent-color: #0a0a0a;
    scrollbar-color: #0a0a0a #f7f7f7;
  }

  *, *::before, *::after { box-sizing: border-box; }

  ::selection {
    background: var(--ink);
    color: var(--paper);
  }

  html {
    background: var(--paper);
    color: var(--ink);
    font-family: var(--font-display);
    font-size: 16px;
    line-height: 1.45;
  }

  body {
    margin: 0;
    min-height: 100svh;
    display: flex;
    flex-direction: column;
    background-color: var(--paper);
    background-image: url("plates/dither-bg.png");
    background-repeat: repeat;
    background-size: 30px auto;
    image-rendering: pixelated;
    caret-color: var(--ink);
  }

  a {
    color: var(--ink);
    text-underline-offset: 3px;
    text-decoration-thickness: 1.5px;
  }
  a:hover {
    background: var(--ink);
    color: var(--paper);
    text-decoration: none;
  }

  button, input, select, textarea {
    font: inherit;
    color: inherit;
    border-radius: 0;
  }

  :focus-visible {
    outline: 2px dotted var(--ink);
    outline-offset: 2px;
  }

  /* 1-bit pixel icon helper */
  .px-icon {
    width: 16px;
    height: 16px;
    flex: none;
    shape-rendering: crispEdges;
    display: block;
  }

  /* Top Menu Bar (50px tall, matching Classic Desktop comp) */
  .topbar {
    position: sticky;
    top: 0;
    z-index: 30;
    min-height: 50px;
    background: var(--white);
    border-bottom: 2px solid var(--ink);
    display: flex;
    align-items: center;
    padding: 0 24px;
    gap: 24px;
  }
  .brand {
    font-family: var(--font-display);
    font-weight: 700;
    font-size: 20px;
    line-height: 1;
    letter-spacing: -0.015em;
    color: var(--ink);
    text-decoration: none;
    white-space: nowrap;
    flex: none;
  }
  .brand:hover {
    background: transparent;
    color: var(--ink);
    text-decoration: underline;
    text-underline-offset: 4px;
  }

  .topnav {
    display: flex;
    align-items: center;
    gap: 20px;
    overflow-x: auto;
    scrollbar-width: none;
    flex: 1;
    min-width: 0;
  }
  .topnav::-webkit-scrollbar { display: none; }

  .nav-link-btn {
    position: relative;
    flex: none;
    background: transparent;
    border: 0;
    padding: 6px 2px;
    font-family: var(--font-display);
    font-size: 16.5px;
    font-weight: 400;
    color: var(--ink);
    cursor: pointer;
    white-space: nowrap;
  }
  .nav-link-btn:hover {
    background: var(--ink);
    color: var(--white);
  }
  .nav-link-btn[aria-current="true"] {
    font-weight: 700;
  }
  .nav-link-btn[aria-current="true"]::after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    border-bottom: 2px solid var(--ink);
  }

  .top-actions {
    flex: none;
    display: flex;
    align-items: center;
  }
  .core-stamp {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 5px 12px;
    background: var(--ink);
    color: var(--white);
    font-family: var(--font-mono);
    font-size: 12.5px;
    font-weight: 700;
    letter-spacing: 0.04em;
    line-height: 1.2;
    white-space: nowrap;
    border: 2px solid var(--ink);
    text-decoration: none;
  }
  .core-stamp:hover {
    background: var(--white);
    color: var(--ink);
  }

  /* 1-bit buttons */
  .btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 7px 14px;
    border: 2px solid var(--ink);
    background: var(--white);
    color: var(--ink);
    font-family: var(--font-mono);
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    white-space: nowrap;
    box-shadow: var(--shadow-ctl);
    text-decoration: none;
  }
  .btn:hover {
    background: var(--ink);
    color: var(--white);
    text-decoration: none;
  }
  .btn:active {
    transform: translate(1px, 1px);
    box-shadow: 1px 1px 0 var(--ink);
  }
  .btn-primary {
    background: var(--ink);
    color: var(--white);
    border: 2px solid var(--ink);
    box-shadow: 3px 3px 0 var(--ink);
    height: 40px;
    padding: 0 22px;
    font-family: var(--font-display);
    font-size: 16.5px;
    font-weight: 700;
    letter-spacing: 0.01em;
  }
  .btn-primary:hover {
    background: var(--white);
    color: var(--ink);
  }
  .btn-bezel {
    position: relative;
    height: 48px;
    padding: 0 28px;
    font-family: var(--font-display);
    font-size: 18px;
    font-weight: 700;
    background: var(--ink);
    color: var(--white);
    border: 2px solid var(--ink);
    outline: 2px solid var(--white);
    outline-offset: -5px;
    box-shadow: 3px 3px 0 var(--ink);
  }
  .btn-bezel:hover {
    background: var(--white);
    color: var(--ink);
    outline-color: var(--ink);
  }
  .btn-ghost {
    box-shadow: none;
    border-width: 1.5px;
  }
  .hero-link {
    font-family: var(--font-display);
    font-size: 18px;
    font-weight: 400;
    color: var(--ink);
    text-decoration: underline;
    text-underline-offset: 5px;
    text-decoration-thickness: 1.5px;
    padding: 6px 4px;
    white-space: nowrap;
  }
  .hero-link:hover {
    background: var(--ink);
    color: var(--white);
    text-decoration: none;
  }

  /* Desktop Stage & Window Grid (Classic Desktop) */
  .desktop-shell {
    flex: 1;
    width: 100%;
    max-width: 1280px;
    margin: 0 auto;
    padding: 48px 36px 56px;
    display: flex;
    flex-direction: column;
    gap: 36px;
  }

  /* First Viewport: 2 staggered floating windows + full-width Tracks & Rules strip */
  .desktop-hero {
    display: grid;
    grid-template-columns: minmax(0, 1.02fr) minmax(0, 1fr);
    gap: 40px 44px;
    align-items: start;
  }
  .win-readme {
    grid-column: 1;
  }
  .win-stages {
    grid-column: 2;
    margin-top: 28px;
  }
  .win-rules {
    grid-column: 1 / -1;
    margin-top: 6px;
  }

  /* Classic 1-bit Window Chrome */
  .win {
    background: var(--white);
    border: 2px solid var(--ink);
    box-shadow: 5px 5px 0 var(--ink);
    min-width: 0;
  }
  .win-bar {
    height: 32px;
    display: flex;
    align-items: center;
    padding: 0 10px 0 12px;
    gap: 10px;
    border-bottom: 2px solid var(--ink);
    background: var(--paper);
    color: var(--ink);
    font-family: var(--font-mono);
    font-size: 13px;
    font-weight: 700;
    user-select: none;
    overflow: hidden;
  }
  .win-bar.is-inverted {
    background: var(--ink);
    color: var(--white);
    justify-content: space-between;
  }
  .win-bar.is-striped {
    background: var(--white);
    color: var(--ink);
  }
  .close-glyph {
    width: 15px;
    height: 15px;
    border: 1.5px solid var(--ink);
    background: var(--white);
    color: var(--ink);
    flex: none;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    position: relative;
  }
  .win-bar.is-inverted .close-glyph {
    border-color: var(--white);
    background: var(--white);
  }
  .close-glyph::before,
  .close-glyph::after {
    content: "";
    position: absolute;
    width: 9px;
    height: 1.5px;
    background: var(--ink);
  }
  .close-glyph::before { transform: rotate(45deg); }
  .close-glyph::after { transform: rotate(-45deg); }

  .title-stripes {
    flex: 1;
    height: 13px;
    background-image: repeating-linear-gradient(
      to bottom,
      var(--ink) 0px,
      var(--ink) 1px,
      var(--white) 1px,
      var(--white) 3px
    );
  }
  .win-bar-title {
    white-space: nowrap;
    letter-spacing: 0.015em;
    overflow: hidden;
    text-overflow: ellipsis;
    min-width: 0;
  }

  /* Window 1: README.md hero */
  .readme-body {
    padding: 36px 38px 40px;
  }
  .hero-title {
    margin: 0;
    font-family: var(--font-display);
    font-size: clamp(2.15rem, 3.85vw, 3.35rem);
    font-weight: 700;
    line-height: 1.04;
    letter-spacing: -0.02em;
    color: var(--ink);
    text-wrap: balance;
  }
  .hero-lead {
    margin: 18px 0 0;
    font-family: var(--font-display);
    font-size: clamp(1rem, 1.3vw, 1.2rem);
    line-height: 1.42;
    color: var(--ink);
    max-width: 36ch;
  }
  .hero-actions {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 22px;
    margin-top: 28px;
  }

  /* Window 2: Core Stages (00–07) 4x2 pixel folder grid */
  .folder-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px 8px;
    padding: 20px 18px 22px;
  }
  .folder-tile {
    position: relative;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
    padding: 12px 6px 10px;
    background: transparent;
    border: 2px solid transparent;
    color: var(--ink);
    cursor: pointer;
    text-align: center;
    min-width: 0;
  }
  .folder-tile:hover {
    border-color: var(--ink);
    background: var(--paper);
  }
  .folder-tile.is-focus {
    background: var(--white);
  }
  .folder-tile.is-focus::after {
    content: "";
    position: absolute;
    inset: 0;
    pointer-events: none;
    background-image:
      linear-gradient(90deg, var(--ink) 50%, transparent 50%),
      linear-gradient(90deg, var(--ink) 50%, transparent 50%),
      linear-gradient(0deg, var(--ink) 50%, transparent 50%),
      linear-gradient(0deg, var(--ink) 50%, transparent 50%);
    background-repeat: repeat-x, repeat-x, repeat-y, repeat-y;
    background-size: 6px 2px, 6px 2px, 2px 6px, 2px 6px;
    background-position: 0 0, 0 100%, 0 0, 100% 0;
    animation: marching-ants 1.2s steps(6) infinite;
  }
  .folder-svg {
    width: 48px;
    height: 36px;
    display: block;
    flex: none;
    shape-rendering: crispEdges;
  }
  .folder-label {
    font-family: var(--font-mono);
    font-size: 11.5px;
    font-weight: 500;
    line-height: 1.25;
    color: var(--ink);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    max-width: 100%;
  }
  .folder-tile.is-done .folder-label::before {
    content: "[x] ";
    font-weight: 700;
  }
  .folder-tile.is-focus .folder-label {
    font-weight: 700;
  }

  /* Window 3: Tracks & Rules bar */
  .rules-strip {
    display: flex;
    flex-wrap: wrap;
    align-items: stretch;
    background: var(--white);
  }
  .rules-cell {
    flex: 1 1 auto;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 13px 16px;
    background: transparent;
    border: 0;
    border-left: 1.5px dotted var(--ink);
    font-family: var(--font-display);
    font-size: 15.5px;
    font-weight: 700;
    color: var(--ink);
    white-space: nowrap;
    cursor: pointer;
    text-decoration: none;
    font-variant-numeric: tabular-nums;
  }
  .rules-cell:first-child {
    border-left: 0;
  }
  .rules-cell:hover {
    background: var(--ink);
    color: var(--white);
  }
  .rules-cell[aria-pressed="true"] {
    background: var(--ink);
    color: var(--white);
  }
  .rules-cell-static {
    cursor: default;
  }
  .rules-cell-static:hover {
    background: transparent;
    color: var(--ink);
  }

  /* Interactive Explorer Window Tabs */
  .win-tabs-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 0 18px 0 14px;
    background: var(--paper);
    border-bottom: 2px solid var(--ink);
    min-height: 46px;
  }
  .tablist {
    display: flex;
    align-items: center;
    gap: 6px;
    overflow-x: auto;
    scrollbar-width: none;
    min-width: 0;
  }
  .tablist::-webkit-scrollbar { display: none; }

  .tab-btn {
    position: relative;
    flex: none;
    background: transparent;
    border: 2px solid transparent;
    border-bottom: 0;
    padding: 8px 14px;
    font-family: var(--font-mono);
    font-size: 12.5px;
    font-weight: 600;
    color: var(--ink);
    cursor: pointer;
    white-space: nowrap;
  }
  .tab-btn:hover {
    background: var(--white);
    border-color: var(--ink);
  }
  .tab-btn[aria-selected="true"] {
    background: var(--white);
    border-color: var(--ink);
    font-weight: 700;
    margin-bottom: -2px;
    padding-bottom: 10px;
  }

  #jump-export {
    height: 32px;
    padding: 0 12px;
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 700;
    box-shadow: none;
  }

  /* Explorer Window Body */
  .win-body {
    padding: 22px 24px 26px;
    background: var(--white);
  }
  .panel-inner {
    display: block;
  }
  .explorer-head {
    display: flex;
    flex-wrap: wrap;
    align-items: baseline;
    justify-content: space-between;
    gap: 8px 16px;
  }
  .explorer-title {
    margin: 0;
    font-family: var(--font-display);
    font-size: 24px;
    font-weight: 700;
    line-height: 1.2;
    color: var(--ink);
  }
  .explorer-note {
    margin: 0;
    font-family: var(--font-mono);
    font-size: 12px;
    color: var(--ink-soft);
  }

  /* Filter Toolbar (4 sharp square controls) */
  .controls {
    display: grid;
    grid-template-columns: 228px 170px 132px minmax(0, 1fr);
    gap: 10px;
    margin-top: 16px;
  }
  .field {
    display: flex;
    flex-direction: column;
    gap: 5px;
    min-width: 0;
  }
  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip-path: inset(50%);
    white-space: nowrap;
    border: 0;
  }
  .field select,
  .field input[type="search"] {
    width: 100%;
    height: 40px;
    padding: 0 12px;
    background: var(--white);
    color: var(--ink);
    border: 2px solid var(--ink);
    box-shadow: var(--shadow-ctl);
    font-family: var(--font-display);
    font-size: 16px;
    font-weight: 700;
    appearance: none;
    -webkit-appearance: none;
  }
  .field select {
    padding-right: 30px;
    cursor: pointer;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='10' viewBox='0 0 12 10'%3E%3Cpolygon points='1,2 11,2 6,9' fill='%230a0a0a'/%3E%3C/svg%3E");
    background-repeat: no-repeat;
    background-position: right 10px center;
  }
  .field input[type="search"] {
    font-weight: 400;
    padding-left: 34px;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 16 16' fill='none' stroke='%230a0a0a' stroke-width='2'%3E%3Ccircle cx='7' cy='7' r='4.5'/%3E%3Cline x1='10.5' y1='10.5' x2='14' y2='14'/%3E%3C/svg%3E");
    background-repeat: no-repeat;
    background-position: 10px center;
  }
  .field input::placeholder {
    color: var(--ink-soft);
  }
  .field select:hover,
  .field input[type="search"]:hover {
    background-color: var(--paper);
  }
  .field-label-vis {
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: var(--ink);
  }

  /* Progress Strip */
  .progress-row {
    margin-top: 18px;
    display: grid;
    grid-template-columns: auto minmax(0, 1fr);
    gap: 14px;
    align-items: center;
    font-family: var(--font-display);
    font-size: 17px;
    line-height: 1.25;
    color: var(--ink);
    font-variant-numeric: tabular-nums;
  }
  .progress-bar-wrap {
    height: 20px;
    border: 1.5px solid var(--ink);
    background-color: var(--paper);
    background-image: var(--stipple-25);
    overflow: hidden;
  }
  .progress-bar-fill {
    height: 100%;
    width: 0%;
    background: var(--ink);
  }

  /* Ledger — exact 8-row core spine */
  .ledger {
    margin-top: 18px;
    border: 2px solid var(--ink);
    background: var(--white);
  }
  .ledger-row {
    position: relative;
    display: grid;
    grid-template-columns: 156px minmax(0, 1fr) auto auto;
    align-items: center;
    gap: 12px;
    min-height: 44px;
    padding: 4px 12px;
    border-top: 1px solid var(--ink);
    background: var(--white);
    cursor: pointer;
    text-align: left;
    width: 100%;
  }
  .ledger-row:first-child { border-top: 0; }
  .ledger-row:hover {
    background: var(--paper);
  }
  .ledger-row.is-focus {
    background-color: #ececec;
    z-index: 2;
  }
  @keyframes marching-ants {
    to { background-position: 16px 0, -16px 100%, 0 -16px, 100% 16px; }
  }
  .ledger-row.is-focus::after {
    content: "";
    position: absolute;
    inset: 1px;
    pointer-events: none;
    background-image:
      linear-gradient(90deg, var(--ink) 50%, transparent 50%),
      linear-gradient(90deg, var(--ink) 50%, transparent 50%),
      linear-gradient(0deg, var(--ink) 50%, transparent 50%),
      linear-gradient(0deg, var(--ink) 50%, transparent 50%);
    background-repeat: repeat-x, repeat-x, repeat-y, repeat-y;
    background-size: 8px 2px, 8px 2px, 2px 8px, 2px 8px;
    background-position: 0 0, 0 100%, 0 0, 100% 0;
    animation: marching-ants 1.2s steps(8) infinite;
  }
  .ledger-row.is-focus {
    outline: none;
  }
  .ledger-row.is-done .ledger-id::before {
    content: "[x] ";
  }
  .ledger-id {
    font-family: var(--font-mono);
    font-size: 15px;
    font-weight: 500;
    color: var(--ink);
    white-space: nowrap;
  }
  .ledger-main {
    min-width: 0;
    font-family: var(--font-display);
    font-size: 16.5px;
    color: var(--ink);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .ledger-hours {
    font-family: var(--font-mono);
    font-size: 14.5px;
    color: var(--ink);
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
    text-align: right;
  }
  .ledger-open {
    background: transparent;
    border: 0;
    padding: 0;
    cursor: pointer;
    text-align: left;
  }

  /* Badges — strict 1-bit polarity & pattern fill (never color alone) */
  .badge {
    display: inline-flex;
    align-items: center;
    padding: 2px 7px;
    border: 1.5px solid var(--ink);
    background: var(--white);
    color: var(--ink);
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 700;
    line-height: 1.2;
    white-space: nowrap;
  }
  .badge-browser { background: var(--white); color: var(--ink); }
  .badge-laptop { background: var(--white); color: var(--ink); border-width: 2px; }
  .badge-homelab { background: var(--paper); color: var(--ink); border-style: dashed; border-width: 2px; }
  .badge-paid { background: var(--ink); color: var(--paper); }
  .badge-neutral { background: var(--paper); color: var(--ink); }

  /* Below-the-fold sections inside Curriculum window */
  .section-head {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 12px;
    margin: 72px 0 0;
    padding-bottom: 6px;
    border-bottom: 2px solid var(--ink);
  }
  .section-head h2 {
    margin: 0;
    font-family: var(--font-display);
    font-size: 19px;
    font-weight: 700;
  }
  .section-head .meta {
    font-family: var(--font-mono);
    font-size: 12.5px;
    color: var(--ink-soft);
    font-variant-numeric: tabular-nums;
  }

  .electives-ledger {
    margin-top: 12px;
  }
  .electives-ledger .ledger-row {
    height: auto;
    min-height: 54px;
    padding: 10px 14px;
    gap: 16px;
    grid-template-columns: 205px minmax(0, 1fr) auto auto;
  }
  .electives-ledger .ledger-hours {
    font-size: 13px;
  }
  .electives-ledger .ledger-main {
    white-space: normal;
  }
  .elective-desc {
    display: block;
    font-size: 13.5px;
    color: var(--ink-soft);
  }

  .empty-state {
    padding: 28px 16px;
    text-align: center;
    font-family: var(--font-mono);
    font-size: 13px;
  }
  .empty-state button { margin-top: 12px; }

  /* Tool Crosswalk Table */
  .table-toolbar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 14px;
  }
  .chip-group {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }
  .chip {
    background: var(--white);
    border: 1.5px solid var(--ink);
    color: var(--ink);
    padding: 5px 10px;
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
  }
  .chip:hover { background: var(--paper); }
  .chip[aria-pressed="true"] {
    background: var(--ink);
    color: var(--paper);
  }
  .table-scroll {
    overflow-x: auto;
    border: 2px solid var(--ink);
    background: var(--white);
  }
  table {
    width: 100%;
    border-collapse: collapse;
    table-layout: fixed;
    font-size: 13px;
  }
  thead {
    background: var(--ink);
    color: var(--paper);
  }
  th {
    text-align: left;
    padding: 9px 10px;
    font-family: var(--font-mono);
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    font-weight: 700;
  }
  td {
    padding: 10px;
    border-top: 1px solid var(--ink);
    vertical-align: top;
    overflow-wrap: break-word;
  }
  td .badge {
    white-space: normal;
    line-height: 1.3;
  }
  tbody tr:nth-child(even) { background: var(--paper); }
  td code {
    font-family: var(--font-mono);
    font-size: 12px;
    border: 1px solid var(--ink);
    padding: 1px 4px;
    background: var(--white);
  }

  .watchlist {
    margin-top: 22px;
    padding: 16px 18px;
    border: 2px solid var(--ink);
    background: var(--ink);
    color: var(--paper);
  }
  .watchlist a { color: var(--paper); }
  .watchlist h2 {
    margin: 0 0 8px;
    font-family: var(--font-mono);
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }
  .watchlist ul {
    margin: 0;
    padding-left: 18px;
    display: grid;
    gap: 5px;
    font-size: 13.5px;
  }

  /* AI-Off Gate Workbench */
  .gate-grid {
    display: grid;
    grid-template-columns: minmax(0, 1.35fr) minmax(260px, 0.95fr);
    gap: 18px;
    align-items: start;
  }
  .surface-box {
    border: 2px solid var(--ink);
    background: var(--white);
    padding: 18px;
  }
  .surface-box h2, .surface-box h3 {
    margin: 0 0 8px;
    font-family: var(--font-display);
  }
  .timer-display {
    font-family: var(--font-mono);
    font-size: clamp(2.4rem, 5vw, 3.6rem);
    font-weight: 700;
    font-variant-numeric: tabular-nums;
    border: 2px solid var(--ink);
    background: var(--paper);
    text-align: center;
    padding: 12px 16px;
    margin: 14px 0;
  }
  .timer-controls {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 14px;
  }
  .check-prompt {
    padding: 12px 14px;
    border: 1.5px dashed var(--ink);
    background: var(--paper);
    font-size: 14px;
    line-height: 1.55;
    margin-bottom: 14px;
  }
  .note-area {
    width: 100%;
    min-height: 110px;
    padding: 10px 12px;
    background: var(--white);
    border: 2px solid var(--ink);
    resize: vertical;
    font-family: var(--font-mono);
    font-size: 12.5px;
    line-height: 1.5;
  }
  pre.status-preview {
    margin: 10px 0 12px;
    padding: 12px;
    background: var(--ink);
    color: var(--paper);
    border: 2px solid var(--ink);
    font-family: var(--font-mono);
    font-size: 12px;
    overflow-x: auto;
    line-height: 1.5;
  }
  .hint-text {
    font-size: 13.5px;
    color: var(--ink-soft);
    margin: 4px 0 0;
  }

  /* Native Dialog Reader */
  dialog {
    width: min(760px, calc(100vw - 24px));
    max-height: calc(100svh - 32px);
    padding: 0;
    border: 2px solid var(--ink);
    box-shadow: 6px 6px 0 var(--ink);
    background: var(--paper);
    color: var(--ink);
  }
  dialog:modal { overscroll-behavior: contain; }
  dialog::backdrop {
    background: rgba(10, 10, 10, 0.55);
  }
  .dlg-head {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 14px;
    padding: 14px 18px;
    border-bottom: 2px solid var(--ink);
    background: var(--ink);
    color: var(--paper);
    position: sticky;
    top: 0;
  }
  .dlg-head h1 {
    margin: 0 0 6px;
    font-size: 19px;
    font-family: var(--font-display);
  }
  .dlg-badges {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }
  .dlg-head .badge {
    background: var(--paper);
    color: var(--ink);
    border-color: var(--paper);
  }
  .dlg-head .btn {
    background: var(--paper);
    color: var(--ink);
    border-color: var(--paper);
    box-shadow: none;
  }
  .dlg-body {
    padding: 18px 20px;
    overflow-y: auto;
    font-size: 14.5px;
    line-height: 1.6;
    max-width: 72ch;
    background: var(--white);
  }
  .dlg-body h3 {
    margin: 18px 0 6px;
    font-family: var(--font-mono);
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    border-bottom: 1.5px solid var(--ink);
    padding-bottom: 3px;
  }
  .dlg-body h3:first-child { margin-top: 0; }
  .dlg-body ul, .dlg-body ol { margin: 0 0 10px; padding-left: 20px; }
  .dlg-body li { margin-bottom: 5px; }
  .dlg-body code {
    font-family: var(--font-mono);
    font-size: 12.5px;
    border: 1px solid var(--ink);
    padding: 0 3px;
    background: var(--paper);
  }
  .dlg-body blockquote {
    margin: 12px 0;
    padding: 10px 14px;
    border: 1.5px dashed var(--ink);
    background: var(--paper);
  }
  .dlg-foot {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    padding: 12px 18px;
    border-top: 2px solid var(--ink);
    background: var(--paper);
  }

  /* Footer window bar below electives */
  .win-footer-bar {
    padding: 12px 18px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 8px 16px;
    font-family: var(--font-mono);
    font-size: 12px;
    color: var(--ink);
    background: var(--paper);
  }

  /* Toast */
  .toast {
    position: fixed;
    bottom: 20px;
    right: 20px;
    z-index: 40;
    padding: 10px 14px;
    background: var(--ink);
    color: var(--paper);
    border: 2px solid var(--ink);
    box-shadow: 3px 3px 0 var(--paper), 5px 5px 0 var(--ink);
    font-family: var(--font-mono);
    font-size: 12.5px;
    opacity: 0;
    pointer-events: none;
  }
  .toast.is-visible { opacity: 1; }

  @media (max-width: 1080px) {
    .desktop-shell {
      padding: 24px 18px 40px;
      gap: 24px;
    }
    .desktop-hero {
      grid-template-columns: 1fr;
      gap: 24px;
    }
    .win-stages {
      grid-column: 1;
      margin-top: 0;
    }
    .readme-body {
      padding: 28px 26px 30px;
    }
    .rules-cell {
      flex: 1 1 33%;
      border-top: 1.5px dotted var(--ink);
    }
    .rules-cell:nth-child(-n+3) { border-top: 0; }
    .rules-cell:nth-child(3n+1) { border-left: 0; }
    .controls {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
    .gate-grid { grid-template-columns: 1fr; }
    table { table-layout: auto; min-width: 760px; }
  }
  @media (max-width: 680px) {
    .topbar {
      padding: 8px 12px;
      gap: 8px 14px;
      height: auto;
      min-height: 50px;
      flex-wrap: wrap;
    }
    .brand { font-size: 16.5px; }
    .topnav {
      gap: 4px 10px;
      order: 3;
      width: 100%;
      flex-basis: 100%;
      flex-wrap: wrap;
      overflow-x: visible;
    }
    .nav-link-btn { font-size: 13.5px; padding: 4px 1px; }
    .top-actions { margin-left: auto; }
    .core-stamp { padding: 3px 8px; font-size: 11px; }
    .hide-sm { display: none; }
    .desktop-shell { padding: 16px 12px 32px; gap: 20px; }
    .win { box-shadow: 3px 3px 0 var(--ink); }
    .readme-body { padding: 20px 18px 22px; }
    .hero-title { font-size: 30px; }
    .hero-lead { font-size: 15.5px; }
    .hero-actions { gap: 14px; margin-top: 20px; }
    .btn-bezel { height: 42px; padding: 0 20px; font-size: 16px; }
    .hero-link { font-size: 16px; }
    .folder-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px 6px;
      padding: 14px 12px 16px;
    }
    .rules-strip { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); }
    .rules-cell {
      padding: 10px 6px;
      font-size: 12px;
      white-space: normal;
      text-align: center;
      border-left: 1.5px dotted var(--ink);
      border-top: 1.5px dotted var(--ink);
    }
    .rules-cell:nth-child(-n+3) {
      grid-column: span 2;
      border-top: 0;
    }
    .rules-cell:nth-child(1) { border-left: 0; }
    .rules-cell:nth-child(4),
    .rules-cell:nth-child(5) {
      grid-column: span 3;
    }
    .rules-cell:nth-child(4) { border-left: 0; }
    .rules-cell-wide { grid-column: 1 / -1; border-left: 0 !important; }
    .win-tabs-bar {
      padding: 8px 12px 0;
      flex-wrap: wrap;
      gap: 8px;
    }
    .tab-btn { padding: 6px 10px; font-size: 11.5px; }
    .tab-btn[aria-selected="true"] { padding-bottom: 8px; }
    #jump-export {
      order: -1;
      width: 100%;
      margin-bottom: 4px;
    }
    .win-body { padding: 14px; }
    .explorer-title { font-size: 20px; }
    .controls { grid-template-columns: 1fr; }
    .progress-row { grid-template-columns: 1fr; gap: 6px; }
    .ledger-row {
      height: auto;
      grid-template-columns: minmax(0, 1fr) auto;
      padding: 10px 12px;
      gap: 4px 10px;
    }
    .ledger-main { grid-column: 1 / -1; white-space: normal; font-size: 14px; order: 3; }
    .ledger-hours { display: none; }
    .electives-ledger .ledger-row { grid-template-columns: minmax(0, 1fr) auto; }
  }
  @media (prefers-reduced-motion: reduce) {
    .ledger-row.is-focus::after,
    .folder-tile.is-focus::after { animation: none; }
  }
  @media (forced-colors: active) {
    .win, .btn, .badge, dialog, .ledger { border-color: CanvasText; }
    .tab-btn[aria-selected="true"]::after { border-bottom-color: Highlight; }
  }
</style>
</head>
<body>

<header class="topbar">
  <a class="brand" href="#top" id="brand-link">Cybersecurity Guided Learning</a>

  <nav class="topnav" aria-label="Primary sections">
    <button type="button" class="nav-link-btn" data-nav="stages" aria-current="true">Stages</button>
    <button type="button" class="nav-link-btn" data-nav="electives">Electives</button>
    <button type="button" class="nav-link-btn" data-nav="crosswalk">Crosswalk</button>
    <button type="button" class="nav-link-btn" data-nav="gate">AI-Off Gate</button>
    <button type="button" class="nav-link-btn" data-nav="roe">ROE</button>
    <button type="button" class="nav-link-btn" data-nav="explorer">Explorer</button>
  </nav>

  <div class="top-actions">
    <a class="core-stamp" href="#explorer-window" id="core-stamp-link">$0 CORE</a>
  </div>
</header>

<div class="desktop-shell" id="top">
  <!-- FIRST VIEWPORT: CLASSIC DESKTOP 3-WINDOW COMPOSITION -->
  <section class="desktop-hero" aria-label="Curriculum overview">
    <!-- WINDOW 1: README.md -->
    <div class="win win-readme">
      <div class="win-bar is-inverted">
        <span class="win-bar-title">README.md</span>
        <span class="close-glyph" aria-hidden="true"></span>
      </div>
      <div class="readme-body">
        <h1 class="hero-title">Cybersecurity Guided Learning</h1>
        <p class="hero-lead">Free, forkable AI + cybersecurity curriculum. Build, break in safe legal labs, fix, and prove.</p>
        <div class="hero-actions">
          <a class="btn btn-bezel" href="https://github.com/poferraz/cybersecurity-guided-learning/fork" target="_blank" rel="noopener noreferrer">Fork &amp; Start</a>
          <a class="hero-link" href="#explorer-window" id="open-explorer-link">Open Explorer &rarr;</a>
        </div>
      </div>
    </div>

    <!-- WINDOW 2: Core Stages (00–07) -->
    <div class="win win-stages" id="stages-window">
      <div class="win-bar is-inverted">
        <span class="win-bar-title">Core Stages (00&ndash;07)</span>
        <span class="close-glyph" aria-hidden="true"></span>
      </div>
      <div class="folder-grid" id="folder-grid" aria-label="Core stage folders"></div>
    </div>

    <!-- WINDOW 3: Tracks & Rules -->
    <div class="win win-rules" aria-label="Tracks and curriculum rules">
      <div class="win-bar is-inverted">
        <span class="win-bar-title">Tracks &amp; Rules</span>
        <span class="close-glyph" aria-hidden="true"></span>
      </div>
      <div class="rules-strip" id="rules-strip"></div>
    </div>
  </section>

  <!-- INTERACTIVE EXPLORER WINDOW -->
  <main class="win" id="explorer-window">
    <div class="win-bar is-inverted">
      <span class="win-bar-title" id="main-bar-title">Curriculum // $0 CORE</span>
      <span class="close-glyph" aria-hidden="true"></span>
    </div>

    <div class="win-tabs-bar">
      <div class="tablist" role="tablist" aria-label="Explorer views">
        <button type="button" class="tab-btn" role="tab" id="tab-curriculum" aria-selected="true" data-panel="panel-curriculum">Curriculum</button>
        <button type="button" class="tab-btn" role="tab" id="tab-crosswalk" aria-selected="false" data-panel="panel-crosswalk">Tool Crosswalk</button>
        <button type="button" class="tab-btn" role="tab" id="tab-gate" aria-selected="false" data-panel="panel-gate">AI-Off Gate</button>
      </div>
      <button type="button" class="btn btn-primary" id="jump-export">Export STATUS.md</button>
    </div>

    <div class="win-body">
      <!-- PANEL 1: CURRICULUM (CORE 00-07) -->
      <div role="tabpanel" id="panel-curriculum" aria-labelledby="tab-curriculum" tabindex="0">
        <div class="panel-inner">
          <div class="explorer-head">
            <h2 class="explorer-title">Core Curriculum Ledger</h2>
            <p class="explorer-note">Select any stage to read its full CONTEXT.md or mark pass locally.</p>
          </div>

          <div class="controls" aria-label="Filter curriculum">
            <div class="field">
              <label class="sr-only" for="filter-track">Track</label>
              <select id="filter-track">
                <option value="fast-14w">fast-14w (140h)</option>
                <option value="standard-24w" selected>standard-24w (192h)</option>
                <option value="slow-34w">slow-34w (220h)</option>
              </select>
            </div>
            <div class="field">
              <label class="sr-only" for="filter-hw">Hardware Tier</label>
              <select id="filter-hw">
                <option value="all">All hardware</option>
                <option value="browser-only">Browser-only</option>
                <option value="laptop-8gb">Laptop 8 GB</option>
                <option value="homelab-16gb">Homelab 16 GB+</option>
                <option value="paid-optional">Paid optional</option>
              </select>
            </div>
            <div class="field">
              <label class="sr-only" for="filter-lane">Role Lane</label>
              <select id="filter-lane">
                <option value="all">All lanes</option>
                <option value="appsec">AppSec</option>
                <option value="red-team">Red Team</option>
                <option value="soc">SOC / DFIR</option>
                <option value="grc">GRC</option>
              </select>
            </div>
            <div class="field">
              <label class="sr-only" for="filter-search">Filter stages &amp; labs</label>
              <input type="search" id="filter-search" placeholder="Filter stages &amp; labs">
            </div>
          </div>

          <div class="progress-row">
            <span id="progress-label">Core progress: 0 / 8 stages passed</span>
            <div class="progress-bar-wrap" aria-hidden="true">
              <div class="progress-bar-fill" id="progress-fill"></div>
            </div>
          </div>

          <div class="ledger" id="core-ledger" aria-label="Core stages 00 through 07"></div>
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
              <label class="sr-only" for="tool-search">Search tools</label>
              <input type="search" id="tool-search" placeholder="Filter tool, license, CVE...">
            </div>
          </div>

          <div class="table-scroll">
            <table>
              <colgroup>
                <col style="width: 4%;">
                <col style="width: 13%;">
                <col style="width: 19%;">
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
            <h2>Deprecation &amp; Paywall Watchlist (Verified Jan 2027)</h2>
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
                Close AI chat tabs before starting the timer. Recall cold, then record <code>pass</code> or <code>fail: &lt;why&gt;</code> honestly.
              </p>

              <div class="field" style="margin-top: 14px;">
                <label class="field-label-vis" for="gate-module">Target Stage / Elective</label>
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
                <label class="field-label-vis" for="gate-notes">Closed-book recall notes (localStorage only)</label>
                <textarea id="gate-notes" class="note-area" placeholder="Write what you explained cold without notes, or fail: <what was still fuzzy>..."></textarea>
              </div>

              <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:12px;">
                <button type="button" class="btn btn-primary" id="gate-mark-pass">Mark pass</button>
                <button type="button" class="btn" id="gate-mark-fail">Mark incomplete</button>
              </div>
            </section>

            <aside class="surface-box" id="status-box" aria-labelledby="export-heading">
              <h2 id="export-heading" style="font-size:18px;">Local Progress &rarr; STATUS.md</h2>
              <p class="hint-text">Stored locally in your browser. Copy into your personal branch's <code>STATUS.md</code>.</p>
              <pre class="status-preview" id="status-preview"></pre>
              <div style="display:flex;flex-wrap:wrap;gap:8px;">
                <button type="button" class="btn btn-primary" id="copy-status">Copy STATUS.md</button>
                <button type="button" class="btn" id="reset-progress">Reset progress</button>
              </div>
              <h2 style="margin-top:22px;font-size:18px;">ROE Guardrails</h2>
              <ul style="margin:0;padding-left:18px;font-size:13px;" id="roe-list"></ul>
            </aside>
          </div>
        </div>
      </div>
    </div>
  </main>

  <!-- SEPARATE BELOW-THE-FOLD WINDOW: ELECTIVES -->
  <section class="win" id="electives-section" aria-label="Optional side branches">
    <div class="win-bar is-striped">
      <span class="title-stripes" aria-hidden="true"></span>
      <span class="win-bar-title">Optional Side Branches<span class="hide-sm"> // Unlock &amp; Cost Gated</span></span>
      <span class="title-stripes" aria-hidden="true"></span>
      <span class="close-glyph" aria-hidden="true"></span>
    </div>
    <div class="win-body" style="padding:16px 24px 22px;">
      <div class="ledger electives-ledger" id="electives-ledger" style="margin-top:0;"></div>
    </div>
  </section>

  <footer class="win win-footer-bar">
    <span>Built from <code>_tools/build_site.py</code> &middot; zero backend &middot; CC BY 4.0 / MIT</span>
    <span>Source: <a href="https://github.com/poferraz/cybersecurity-guided-learning" target="_blank" rel="noopener noreferrer">poferraz/cybersecurity-guided-learning</a> &middot; authorized labs only</span>
  </footer>
</div>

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

<dialog id="roe-dialog" aria-labelledby="roe-dlg-title">
  <div class="dlg-head">
    <div>
      <h1 id="roe-dlg-title">ROE.md // Rules of Engagement</h1>
      <div class="dlg-badges"><span class="badge">Authorized labs only</span></div>
    </div>
    <form method="dialog">
      <button type="submit" class="btn" aria-label="Close ROE dialog">Close</button>
    </form>
  </div>
  <div class="dlg-body">
    <ul id="roe-dialog-list"></ul>
    <p><a href="https://github.com/poferraz/cybersecurity-guided-learning/blob/main/_shared/ROE.md" target="_blank" rel="noopener noreferrer">Read full _shared/ROE.md on GitHub</a></p>
  </div>
</dialog>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script id="site-data" type="application/json">__SITE_DATA__</script>
<script>
(() => {
  "use strict";

  const DATA = JSON.parse(document.getElementById("site-data").textContent);
  const STORAGE_KEY = "cyber_guided_learning_state_v1";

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
    const codes = [];
    s = s.replace(/`([^`]+)`/g, (_, c) => {
      codes.push(`<code>${c}</code>`);
      return `\u0000C${codes.length - 1}\u0000`;
    });
    s = s.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g, (_, label, url) =>
      `<a href="${safeUrl(url.replace(/&amp;/g, "&"))}" target="_blank" rel="noopener noreferrer">${label}</a>`
    );
    const baseUrl = `https://github.com/poferraz/cybersecurity-guided-learning/blob/main/${basePath}`;
    s = s.replace(/\[([^\]]+)\]\(((?:\.\.?\/|stages\/|electives\/|_shared\/)[^)\s]+)\)/g, (_, label, rel) => {
      let resolved = baseUrl;
      try { resolved = new URL(rel.replace(/&amp;/g, "&"), baseUrl).href; } catch {}
      return `<a href="${safeUrl(resolved)}" target="_blank" rel="noopener noreferrer">${label}</a>`;
    });
    s = s.replace(/(^|[\s(>])(https?:\/\/[^\s)<,;]+)/g, (m, pre, url) => {
      const clean = url.replace(/[.)]+$/, "");
      const trail = url.slice(clean.length);
      return `${pre}<a href="${safeUrl(clean.replace(/&amp;/g, "&"))}" target="_blank" rel="noopener noreferrer">${clean}</a>${trail}`;
    });
    s = s.replace(/\*\*\*([^*]+)\*\*\*/g, "<strong><em>$1</em></strong>");
    s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/\*([^*\n]+)\*/g, "<em>$1</em>");
    s = s.replace(/\u0000C(\d+)\u0000/g, (_, i) => codes[Number(i)]);
    return s;
  }

  function formatBlockMd(raw, basePath = "README.md") {
    if (!raw) return "";
    const lines = raw.split(/\r?\n/);
    const out = [];
    let listType = null;
    const closeList = () => { if (listType) { out.push(`</${listType}>`); listType = null; } };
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
      "browser-only": ["badge-browser", "$0"],
      "laptop-8gb": ["badge-laptop", "$0"],
      "homelab-16gb": ["badge-homelab", "16G+"],
      "paid-optional": ["badge-paid", "PAID"]
    };
    const [cls, label] = map[tier] || ["badge-neutral", tier];
    return `<span class="badge ${cls}">${esc(label)}</span>`;
  }

  function hwFullLabel(tier) {
    const map = {
      "browser-only": ["badge-browser", "Browser-only · $0"],
      "laptop-8gb": ["badge-laptop", "Laptop 8 GB · $0"],
      "homelab-16gb": ["badge-homelab", "Homelab 16 GB+ · $0 OSS"],
      "paid-optional": ["badge-paid", "Paid optional"]
    };
    const [cls, label] = map[tier] || ["badge-neutral", tier];
    return `<span class="badge ${cls}">${esc(label)}</span>`;
  }

  const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
  const panels = Array.from(document.querySelectorAll('[role="tabpanel"]'));
  const navBtns = Array.from(document.querySelectorAll("[data-nav]"));
  const mainBarTitle = document.getElementById("main-bar-title");
  const explorerWin = document.getElementById("explorer-window");

  const barTitles = {
    "panel-curriculum": "Curriculum // $0 CORE",
    "panel-crosswalk": `Tool Crosswalk // ${DATA.crosswalk.tools.length} Categories`,
    "panel-gate": "AI-Off Gate // Closed-Book Check"
  };

  function setNavActive(navKey) {
    navBtns.forEach((b) => b.setAttribute("aria-current", String(b.dataset.nav === navKey)));
  }

  function selectTab(tab, focusIt = false, navOverride = null) {
    for (const t of tabs) {
      const active = t === tab;
      t.setAttribute("aria-selected", String(active));
      t.tabIndex = active ? 0 : -1;
      const p = document.getElementById(t.dataset.panel);
      if (active) {
        p.removeAttribute("hidden");
        p.setAttribute("tabindex", "0");
        mainBarTitle.textContent = barTitles[p.id] || "Curriculum // $0 CORE";
      } else {
        p.setAttribute("hidden", "until-found");
        p.removeAttribute("tabindex");
      }
    }
    const navMap = { "tab-curriculum": "explorer", "tab-crosswalk": "crosswalk", "tab-gate": "gate" };
    setNavActive(navOverride || navMap[tab.id] || "stages");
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

  const roeDlg = document.getElementById("roe-dialog");
  navBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const k = btn.dataset.nav;
      if (k === "stages") {
        setNavActive("stages");
        window.scrollTo({ top: 0, behavior: "smooth" });
      } else if (k === "electives") {
        setNavActive("electives");
        document.getElementById("electives-section").scrollIntoView({ behavior: "smooth", block: "start" });
      } else if (k === "crosswalk") {
        selectTab(document.getElementById("tab-crosswalk"), false, "crosswalk");
        explorerWin.scrollIntoView({ behavior: "smooth", block: "start" });
      } else if (k === "gate") {
        selectTab(document.getElementById("tab-gate"), false, "gate");
        explorerWin.scrollIntoView({ behavior: "smooth", block: "start" });
      } else if (k === "roe") {
        roeDlg.showModal();
      } else if (k === "explorer") {
        selectTab(document.getElementById("tab-curriculum"), false, "explorer");
        explorerWin.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    });
  });

  document.getElementById("brand-link").addEventListener("click", (e) => {
    e.preventDefault();
    selectTab(document.getElementById("tab-curriculum"), false, "stages");
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  ["open-explorer-link", "core-stamp-link"].forEach((id) => {
    document.getElementById(id).addEventListener("click", (e) => {
      e.preventDefault();
      selectTab(document.getElementById("tab-curriculum"), false, "explorer");
      explorerWin.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });

  const fTrack = document.getElementById("filter-track");
  const fHw = document.getElementById("filter-hw");
  const fLane = document.getElementById("filter-lane");
  const fSearch = document.getElementById("filter-search");

  function trackTotal(key) {
    return DATA.stages.reduce((sum, s) => sum + (s.hours?.[key] || 0), 0);
  }

  ["fast-14w", "standard-24w", "slow-34w"].forEach((key) => {
    const opt = fTrack.querySelector(`option[value="${key}"]`);
    if (opt) opt.textContent = `${key} (${trackTotal(key)}h)`;
  });

  fTrack.value = state.track;
  fHw.value = state.hw;
  fLane.value = state.lane;

  let selectedFolderId = "";

  function folderSvg(isFocus, isDone, idx) {
    const patId = `fd-${idx}`;
    const bodyFill = isFocus ? `url(#${patId})` : "#ffffff";
    const tabFill = isDone ? "#0a0a0a" : (isFocus ? `url(#${patId})` : "#ffffff");
    const defs = isFocus
      ? `<defs><pattern id="${patId}" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="4" fill="#ffffff"/><rect width="2" height="2" fill="#0a0a0a"/><rect x="2" y="2" width="2" height="2" fill="#0a0a0a"/></pattern></defs>`
      : "";
    return `<svg class="folder-svg" viewBox="0 0 48 36" aria-hidden="true">${defs}<path d="M2 5h16l4 4h24v24H2z" fill="${bodyFill}" stroke="#0a0a0a" stroke-width="2"/><path d="M2 5h16l4 4H2z" fill="${tabFill}" stroke="#0a0a0a" stroke-width="2"/><line x1="2" y1="14" x2="46" y2="14" stroke="#0a0a0a" stroke-width="2"/></svg>`;
  }

  function renderFolders() {
    const grid = document.getElementById("folder-grid");
    const focusId = selectedFolderId || focusStageId();
    grid.innerHTML = DATA.stages.map((s, idx) => {
      const isDone = Boolean(state.passed[s.id]);
      const isFocus = s.id === focusId;
      return `
        <button type="button" class="folder-tile ${isDone ? "is-done" : ""} ${isFocus ? "is-focus" : ""}" data-folder="${esc(s.id)}" title="${esc(s.fullTitle)}">
          ${folderSvg(isFocus, isDone, idx)}
          <span class="folder-label">${esc(s.id)}</span>
        </button>`;
    }).join("");
    grid.querySelectorAll("[data-folder]").forEach((btn) => {
      btn.addEventListener("click", () => {
        selectedFolderId = btn.dataset.folder;
        renderFolders();
        openDetail(btn.dataset.folder);
      });
    });
  }

  function renderRulesStrip() {
    const strip = document.getElementById("rules-strip");
    const tracks = ["fast-14w", "standard-24w", "slow-34w"].map((k) =>
      `<button type="button" class="rules-cell" data-track-pick="${k}" aria-pressed="${String(state.track === k)}">${k} (${trackTotal(k)}h)</button>`
    ).join("");
    strip.innerHTML = [
      tracks,
      `<button type="button" class="rules-cell" data-rule-nav="electives">${DATA.electives.length} side branches</button>`,
      `<a class="rules-cell" href="https://github.com/poferraz/cybersecurity-guided-learning/blob/main/.agents/skills/guided-learning-tutor/SKILL.md" target="_blank" rel="noopener noreferrer">LearnLM Tutor</a>`,
      `<button type="button" class="rules-cell rules-cell-wide" data-rule-nav="roe">MIT / CC BY 4.0 &middot; Authorized labs only</button>`
    ].join("");
    strip.querySelectorAll("[data-track-pick]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.track = btn.dataset.trackPick;
        fTrack.value = state.track;
        saveState();
        renderCurriculum();
        renderRulesStrip();
        showToast(`Track set to ${state.track} (${trackTotal(state.track)}h)`);
      });
    });
    strip.querySelector('[data-rule-nav="electives"]')?.addEventListener("click", () => {
      setNavActive("electives");
      document.getElementById("electives-section").scrollIntoView({ behavior: "smooth", block: "start" });
    });
    strip.querySelector('[data-rule-nav="roe"]')?.addEventListener("click", () => roeDlg.showModal());
  }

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

  function focusStageId() {
    if (!Object.keys(state.passed).length && DATA.stages.some((s) => s.id === "01_fit-gate")) {
      return "01_fit-gate";
    }
    return DATA.stages.find((s) => !state.passed[s.id])?.id || "";
  }

  function renderLedger(containerId, items, isCore) {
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
    const focusId = isCore ? focusStageId() : "";
    el.innerHTML = filtered.map((m) => {
      const isDone = Boolean(state.passed[m.id]);
      const isFocus = isCore && m.id === focusId;
      const hrs = isCore && m.hours[state.track] ? `${m.hours[state.track]}h` : m.cost.split("(")[0].trim();
      const summary = m.oneJob || m.description;
      const badgeHtml = isCore ? `<span class="badge badge-browser">$0</span>` : hwBadge(m.hardwareTier);
      const hrsText = (!isCore && hrs === "$0") ? "Free" : hrs;
      return `
        <button type="button" class="ledger-row ${isDone ? "is-done" : ""} ${isFocus ? "is-focus" : ""}" data-open="${esc(m.id)}">
          <span class="ledger-id">${esc(m.id)}</span>
          <span class="ledger-main">${isCore ? esc(summary) : `<strong>${esc(m.title)}</strong><span class="elective-desc">${esc(summary)}</span>`}</span>
          <span class="ledger-hours">${esc(hrsText)}</span>
          <span class="ledger-tier">${badgeHtml}</span>
        </button>`;
    }).join("");

    el.querySelectorAll("[data-open]").forEach((btn) => {
      btn.addEventListener("click", () => openDetail(btn.dataset.open));
    });
  }

  function renderCurriculum() {
    renderFolders();
    renderRulesStrip();
    renderLedger("core-ledger", DATA.stages, true);
    renderLedger("electives-ledger", DATA.electives, false);
    renderProgress();
  }

  function renderProgress() {
    const done = DATA.stages.filter((s) => state.passed[s.id]).length;
    const total = DATA.stages.length;
    const pct = total ? Math.round((done / total) * 100) : 0;
    document.getElementById("progress-label").textContent = `Core progress: ${done} / ${total} stages passed`;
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
      hwFullLabel(m.hardwareTier),
      `<span class="badge">${esc(m.cost)}</span>`,
      m.hoursRaw ? `<span class="badge">${esc(m.hoursRaw)}</span>` : "",
      m.unlock ? `<span class="badge">Unlock: ${esc(m.unlock)}</span>` : ""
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

  [dlg, roeDlg].forEach((d) => {
    if (!("closedBy" in HTMLDialogElement.prototype)) {
      let pressedOut = false;
      const isOut = (e) => {
        const r = d.getBoundingClientRect();
        return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
      };
      d.addEventListener("pointerdown", (e) => { pressedOut = isOut(e); });
      d.addEventListener("pointerup", (e) => { if (pressedOut && isOut(e)) d.close(); });
    } else {
      d.setAttribute("closedby", "any");
    }
  });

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
      tbody.innerHTML = `<tr><td colspan="7" style="text-align:center;padding:24px;">No tools match that filter.</td></tr>`;
      return;
    }
    tbody.innerHTML = rows.map((t) => {
      const pairCls = t.isMismatch ? "badge-paid" : (t.group === "missing-2027" ? "badge-homelab" : "badge-browser");
      return `<tr>
        <td style="font-family:var(--font-mono);">${esc(t.num)}</td>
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
    selectTab(document.getElementById("tab-gate"), false, "gate");
    document.getElementById("export-heading").scrollIntoView({ behavior: "smooth", block: "center" });
  });

  const roeHtml = DATA.roe.map((r) => `<li>${esc(r)}</li>`).join("");
  document.getElementById("roe-list").innerHTML = roeHtml;
  document.getElementById("roe-dialog-list").innerHTML = roeHtml;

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
    plate_src = ROOT / "assets" / "plates" / "dither-bg.png"
    if plate_src.is_file():
        plate_dst = OUT_DIR / "plates"
        plate_dst.mkdir(parents=True, exist_ok=True)
        shutil.copy2(plate_src, plate_dst / "dither-bg.png")
    rendered = HTML_TEMPLATE.replace("__SITE_DATA__", safe_json_for_script(payload))
    (OUT_DIR / "index.html").write_text(rendered, encoding="utf-8", newline="\n")
    (OUT_DIR / ".nojekyll").write_text("", encoding="utf-8")

    print(
        f"built docs/index.html: {len(stages)} stages, {len(electives)} electives, "
        f"{len(crosswalk['tools'])} tool rows ({len(rendered.encode('utf-8'))} bytes)"
    )


if __name__ == "__main__":
    main()
