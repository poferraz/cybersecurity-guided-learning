---
name: Cybersecurity Guided Learning
description: Free, forkable AI + cybersecurity curriculum dressed in austere 1-bit monochrome desktop minimalism.
colors:
  paper: "#f7f7f7"
  white: "#ffffff"
  ink: "#0a0a0a"
  ink-soft: "#3a3a39"
  focus-wash: "#ececec"
typography:
  display:
    fontFamily: "Scada, ui-sans-serif, system-ui, sans-serif"
    fontSize: "33px"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  wordmark:
    fontFamily: "Scada, ui-sans-serif, system-ui, sans-serif"
    fontSize: "23px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.015em"
  heading:
    fontFamily: "Scada, ui-sans-serif, system-ui, sans-serif"
    fontSize: "19px"
    fontWeight: 700
    lineHeight: 1.25
  body:
    fontFamily: "Scada, ui-sans-serif, system-ui, sans-serif"
    fontSize: "16.5px"
    fontWeight: 400
    lineHeight: 1.45
  mono:
    fontFamily: "JetBrains Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    fontSize: "13.5px"
    fontWeight: 500
    lineHeight: 1.4
  label:
    fontFamily: "JetBrains Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    fontSize: "12px"
    fontWeight: 700
    lineHeight: 1.2
rounded:
  none: "0px"
spacing:
  xs: "6px"
  sm: "10px"
  md: "16px"
  lg: "22px"
  xl: "36px"
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "Scada 16.5px"
    rounded: "{rounded.none}"
    padding: "0 22px"
    height: "38px"
  button-default:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "JetBrains Mono 13px"
    rounded: "{rounded.none}"
    padding: "7px 14px"
  badge-core-free:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    typography: "JetBrains Mono 12px"
    rounded: "{rounded.none}"
    padding: "2px 7px"
  badge-paid-gate:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "JetBrains Mono 12px"
    rounded: "{rounded.none}"
    padding: "2px 7px"
---

# Design System: Cybersecurity Guided Learning

## Overview
**Creative North Star: "One-Bit Desk"**

Cybersecurity Guided Learning rejects dark neon-green hacker clichés, padlocks, glowing edges, and generic slate developer-docs templates. Its visual world draws from early 1-bit personal workstation operating systems filtered through modern minimalist restraint: crisp binary polarity, ordered checkerboard stipple dithers, pinstriped window titlebars, sharp zero-radius borders, hard pixel offset shadows, and a single marching-ants focus state.

Every learning surface—from the light/dark GitHub README banners (`1200×360`) and Open Graph social preview (`1280×640`) to the zero-backend static curriculum explorer (`docs/index.html`)—speaks this same stark civic-workstation grammar. Color never carries meaning alone; polarity inversion, stroke style, and stipple pattern do the signaling cleanly for all learners.

**Key Characteristics:**
- Pure binary polarity (`#f7f7f7` / `#ffffff` paper vs. `#0a0a0a` carbon ink; exact `#000000` / `#ffffff` inversion in standalone GitHub SVGs).
- Ordered 50% checkerboard stipple desktop ground (`assets/plates/dither-bg.png`, tiled crisp at `background-size: 30px auto` = exact 2px cells with `image-rendering: pixelated`).
- Sharp square geometry (`0px` radius), `2px solid #0a0a0a` window frames, and hard pixel offset shadows (`4px 4px 0 #0a0a0a`).
- Self-hosted `Scada` + `JetBrains Mono` WOFF2 fonts (`docs/fonts/`) with zero external font requests and strict CSP (`font-src 'self'`).
- One authored motion: `steps(8)` marching-ants dashed border around the active focus stage (`01_fit-gate` by default, paused under `prefers-reduced-motion`).

## Colors
Strictly achromatic 1-bit monochrome—zero hue accents anywhere.

### Neutral
- **Paper** (`#f7f7f7`): Window interiors, top menu bar, default button ground, and main reading canvas.
- **White** (`#ffffff`): Crisp input controls, core stage ledger rows, and `$0` stamp fills.
- **Ink** (`#0a0a0a`): Primary typography, `2px` window borders, hard pixel shadows, solid active selections, inverted titlebars, and `PAID` warning stamps.
- **Ink Soft** (`#3a3a39`): Placeholder text and secondary metadata inside footers and hint lines.
- **Focus Wash** (`#ececec`): Flat quiet tint inside the active marching-ants stage row so body text stays razor-readable with zero stipple behind letters.

### Named Rules
**The Polarity Means State Rule.** Never add red, green, amber, or blue accents. `$0` core stages stay light boxed (`1.5px` solid); `16 GB+` homelab hardware shifts to bold dashed border (`2px dashed`); `PAID` optional branches invert to solid ink (`#0a0a0a` background, `#f7f7f7` text).

## Typography
**Display / Body Fonts:** `Scada` (400, 700; fallback `ui-sans-serif, system-ui, sans-serif`) for crisp upright geometric readability at display and body scales.
**Label / Data / Code Font:** `JetBrains Mono` (400–700 variable; fallback `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`) exclusively for stage IDs, hour counts, cost stamps, titlebars, `STATUS.md` YAML, and timer digits.
*(Standalone GitHub SVGs in `assets/*.svg` use system `ui-monospace` because GitHub strips external fonts inside README SVG renders.)*

### Hierarchy
- **Display** (Scada 700, `33px`, line-height `1.15`, tracking `-0.015em`): Explorer `<h1>` headline.
- **Wordmark** (Scada 700, `23px`, line-height `1`): Top menu bar product name.
- **Heading** (Scada 700, `19px`, line-height `1.25`): Section headings and secondary dialogs.
- **Body** (Scada 400, `16.5px`, line-height `1.45`): Lead tagline and stage descriptions.
- **Mono Data** (JetBrains Mono 500, `13.5px`): Stage slugs (`00_setup`–`07_launch`), hour readouts, window bar titles.
- **Label / Stamp** (JetBrains Mono 700, `12px`): `$0`, `16G+`, `PAID`, table headers, chips.

## Layout
A two-window File-Browser Shell centered over the tiled 1-bit stipple desktop (`max-width: 1344px`, `padding: 42px 34px 48px 36px`, `gap: 36px`):
- **Top menu bar:** sticky `54px` bar, `2px` bottom rule, single-line wordmark, 3 view tabs (`Curriculum`, `Tool Crosswalk`, `AI-Off Gate`), right-aligned inverted `Export STATUS.md` button (`186px × 38px`).
- **Left `INDEX` window (`234px`, sticky `top: 74px`, `min-height: 626px`):** pinstriped titlebar, 6 pixel-icon navigation buttons (`Core (00-07)`, `Electives (4)`, `Crosswalk (20)`, `AI-Off Gate`, `ROE.md`, `STATUS.md`).
- **Right main window (`minmax(0, 1fr)`, `min-height: 626px`):** solid inverted black titlebar (`Curriculum // $0 CORE`), `<h1>`, single-line tagline, 4-column inline filter bar (`228px / 170px / 124px / 1fr`), progress meter, and all 8 core stages fitting cleanly inside `1344×756` without scrolling.
- **Below the fold:** separate `Optional Side Branches` pinstriped window and crisp footer bar.
- **Responsive breakpoints:** `≤1080px` collapses the sidebar into a wrapping horizontal button strip above the main window; `≤680px` stacks filters and ledger rows, hides `// Unlock & Cost Gated` titlebar suffix with ellipsis safety, and sizes `Export STATUS.md` fluidly.

## Elevation & Depth
Depth comes exclusively from hard binary offset shadows—zero blur, zero gradients, zero glassmorphism.

**Shadow Vocabulary:**
- Window chrome: `4px 4px 0 #0a0a0a`
- Form controls & standard buttons: `2px 2px 0 #0a0a0a`
- Native modal dialogs: `6px 6px 0 #0a0a0a`
- Active press feedback: `translate(1px, 1px)` with shadow collapsing to `1px 1px 0 #0a0a0a`

## Shapes
- **Corner radius:** `0px` everywhere across windows, buttons, inputs, stamps, dialogs, and pixel icons.
- **Borders:** `2px solid #0a0a0a` on outer windows, controls, ledgers, and dialogs; `1px solid #0a0a0a` on interior row dividers and progress track.
- **Iconography:** crisp `16×16` integer-grid inline SVGs (`shape-rendering="crispEdges"`), never emoji or mixed icon packs.
- **Brand emblem:** `16×16` square-frame `>_` pixel terminal mark (no padlocks, skulls, or hooded figures), shipped in light (`assets/banner-light.svg`), inverted dark (`assets/banner-dark.svg`), and `1280×640` Open Graph card (`assets/social-preview.svg` + `assets/social-preview.png`).

## Components
- **Window Titlebars:** Pinstriped (`repeating-linear-gradient` `1px` black / `2px` paper) for auxiliary/secondary windows (`INDEX`, `Optional Side Branches`); solid inverted `#0a0a0a` for the primary active workspace (`Curriculum // $0 CORE`).
- **Buttons:** Inverted primary (`#0a0a0a` bg / `#f7f7f7` text, flips on hover) and bordered default (`#f7f7f7` bg / `#0a0a0a` text / `2px` hard shadow, inverts on hover). Focus uses `2px dotted #0a0a0a` with `2px` offset.
- **Filter Controls:** Sharp `40px`-tall `select` and `search` inputs with `2px` borders, `2px` hard shadow, inline SVG chevron/magnifier.
- **Stage Ledger Row:** Compact `41px` full-width clickable row (`slug · summary · hours · stamp`); active focus stage uses flat `#ececec` wash and `steps(8)` marching-ants border; completed stages prefix `[x] ` in monospace.
- **Badges:** `$0` (`1.5px` solid white), `16G+` (`2px` dashed paper), `PAID` (solid inverted `#0a0a0a`).
- **Native Dialog Reader:** `<dialog>` with inverted sticky header, `6px` hard shadow, `closedby="any"` + pointer light-dismiss fallback.

## Do's and Don'ts
### Do:
- **Do** keep the `dither-bg.png` tile scaled at an exact integer cell divisor (`background-size: 30px auto` for the `120×400` 8px-cell tile) with `image-rendering: pixelated` so edges never moiré.
- **Do** maintain strict light/dark parity on GitHub banners (`assets/banner-light.svg` and `assets/banner-dark.svg`) using pure `#FFFFFF` and `#000000`.
- **Do** pair every state distinction with border style, inversion, or text (`[x]`, `$0`, `16G+`, `PAID`) so nothing relies on color.
- **Do** self-host all fonts inside `docs/fonts/` and rebuild `docs/index.html` exclusively via `python3 -I _tools/build_site.py`.

### Don't:
- **Don't** introduce matrix green neon, purple cyberpunk gradients, glowing borders, padlocks, or skulls.
- **Don't** place stipple dithers directly behind body copy or ledger descriptions—use flat `#f7f7f7`, `#ffffff`, or `#ececec`.
- **Don't** re-add external Google Fonts links or loosen the `font-src 'self'` CSP in `_tools/build_site.py`.
- **Don't** invent star counts, learner totals, testimonials, or unverified tool benchmarks inside banners, cards, or explorer copy.
