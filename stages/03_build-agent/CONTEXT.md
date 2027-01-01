---
title: "03_build-agent — Build ADK + MCP Agent (v1.0-baseline)"
description: "Ship a 3-tool Google ADK v2.0 + local MCP agent with untrusted RAG and explicit permissions ($0)."
type: stage
stage: 03_build-agent
cost: "$0"
hours: "Fast 22h | Std 32h | Slow 36h"
hardware_tier: "laptop-8gb"
lanes: "all"
---

# 03_build-agent — Build ADK + MCP Agent (`v1.0-baseline`)

One job: build the small intentionally basic agent you will later threat-model, attack, and harden (`v1.0-baseline`).

## Inputs
- Working (this run): `../02_foundations/output/gemini-flash-cli/`
- Reference (every run): `../../_shared/ROE.md`
- Reference (every run): `../../_shared/pacing-matrix.md`

Do NOT load: `_archive/`, `_handoff/`, or Stages `04`–`07`.

## Process
1. **Model & Agent fundamentals (Month 3 — ~10–12 `Google Skills` credits):**
   - *Hugging Face LLM Course* **Chapter 1 only** (cut Ch 2–4 PyTorch fine-tuning): https://huggingface.co/learn/llm-course/chapter1/1
   - *Hugging Face Agents Course* Unit 1: https://huggingface.co/learn/agents-course/unit1/introduction
   - *Google Skills* Function Calling lab (read brief before starting unpausable timer!): https://www.skills.google/course_templates/959
2. **Build 3-tool `Google ADK` v2.0 agent:** Choose Python (`google-adk`, https://github.com/google/adk-python) or TypeScript (`@google/adk` — recommended for `fast-14w`, https://developers.googleblog.com/introducing-agent-development-kit-for-typescript-build-ai-agents-with-the-power-of-a-code-first-approach/). Docs: https://docs.cloud.google.com/gemini/platform/build/adk. Give it 3 simple tools (e.g., read local synthetic note, search notes, draft summary) + an audit log.
3. **Decouple tools via local MCP:** Complete *Claude Academy Intro to MCP* (browse https://academy.claude.com/courses) and *APIsec MCP Security Fundamentals* (https://au.apisec.ai/courses). Move the tools behind a local MCP server (inspect schemas/calls via `MCP Inspector` and note how **OAuth 2.1 / Keycloak** handles non-human token binding).
4. **Add untrusted-document RAG:** Study *OpenAI Academy* RAG & Agentic Systems courses (https://help.openai.com/en/articles/20001270-openai-academy-courses). Add ingestion for a synthetic untrusted text/markdown file, document every permission granted, draw the trust-boundary architecture diagram, and tag **`v1.0-baseline`**.

## Outputs
- `agent-v1/` (code + README + synthetic test docs, tagged `v1.0-baseline`) → `output/`
- `architecture-trust-boundaries.md` → `output/`
- `check.md` → `./check.md`

## Check
**AI-off + run check:** Verify a stranger can inspect `output/architecture-trust-boundaries.md` (model, system prompt, MCP tools, untrusted RAG data, user) with every trust boundary circled and every tool permission listed, and confirm zero real secrets/PII in synthetic docs. Write `pass` / `fail: <why>` in `check.md`, update `STATUS.md`, and open [04_threat-model](../04_threat-model/CONTEXT.md).
