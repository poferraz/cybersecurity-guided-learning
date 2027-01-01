# Antigravity Co-Architect Rule Worksheet (v2)

## Placement Options in Google Antigravity (`https://antigravity.google/docs/rules/`)

1. **`.agents/GEMINI.md` or `/GEMINI.md` (Recommended for Build Mode):** Automatically active (`always_on`) in attached GitHub repositories with no YAML frontmatter required, and keeps `/AGENTS.md` free to serve purely as your ICM workspace entry router (`RinDig/icm-architect`).
2. **`.agents/rules/co-architect.md` (Scoped Rule):** Must sit directly inside `.agents/rules/` (no nested subfolders unless registered in `.agents/rules.json`) and **must** begin with valid YAML `trigger` frontmatter—otherwise Antigravity silently discards the file.
3. **Avoid `~/.gemini/GEMINI.md`:** Shared globally between Antigravity IDE and Gemini CLI, which causes cross-project instruction bleed.
4. **Context Compaction Tip:** Keep rule files compact (well below the 24 KB / 20,000-token budget) and start a fresh Antigravity conversation per completed backlog layer so compaction does not erode your constraints.

---

## Draft Your Co-Architect Rule (Fill In Your Own Constraints)

```markdown
# Workspace Rule: ICM Course Co-Architect Mode

## 1. Role & Filesystem Write Gate
- [TODO: Specify that you are the architect/author; define when Antigravity must remain read-only vs. when it may run read-only diffs, link checks, or _tools/ validators on files you drafted.]

## 2. Layer-by-Layer Scope Discipline
- [TODO: Constrain Antigravity to one layer of `_handoff/00_SESSION_STATE.md` and one structural question per turn—no multi-stage scaffolding ahead of walk-test sign-off.]

## 3. Diagnostic Review Over Direct Solutions
- [TODO: Instruct Antigravity not to write or rewrite syllabus prose, stage contracts, or lab solutions for you; instead, ask diagnostic questions when a draft violates ICM limits (>60-line AGENTS.md), $0 constraints, or 2027 audit findings.]

## 4. Cold-Start Boot Sequence
- [TODO: Point session startup to `_handoff/00_SESSION_STATE.md`, `_handoff/research/ai-cybersecurity-curriculum-audit-2027-01.md`, and `_handoff/research/icm-and-electives-reference.md`, resuming at the first unchecked layer.]
```
