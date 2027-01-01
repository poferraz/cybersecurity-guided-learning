# Side Course: AI Hacking (Offensive AI Security)

Companion to `break-into-ai-cybersecurity-complete-course.md`. Source inspiration: @hackedbyilan's 7-step AI hacking roadmap carousel (2026-12-23), rebuilt here as a hands-on curriculum in our own structure.

**Who it's for:** learners in Phase 4–5 of the main course, or anyone with basic web security who wants the offensive AI specialisation.
**Length:** 6 weeks, 5–8 hrs/week (~35–45 hrs). Free-first.
**Rule zero:** only attack systems you own or labs built for it (FinBot, PortSwigger labs, your own agents). Bug bounty only inside a program's published scope. No exceptions.

## Week 1 — Web basics first (the unglamorous prerequisite)
AI apps are web apps with a model inside. Most "AI hacks" are classic flaws wearing a prompt costume.
- HTTP deep-dive: requests, cookies, sessions, auth, APIs (PortSwigger Web Security Academy, Apprentice server-side labs: SQLi, authentication, access control, SSRF)
- OWASP Top 10 (web) — map each item to "how does this look when an LLM is in the loop?"
- Checkpoint: explain, without notes, how improper output handling (LLM05) becomes XSS/SQLi/command execution.

## Week 2 — How LLMs actually break
- Andrej Karpathy's intro to LLMs (how tokens, context, training and inference work — why the model cannot reliably separate instruction from data)
- OWASP Top 10 for LLM Applications 2025, read in full; write a one-line attack + one-line defence for each
- OWASP Agentic threats overview: tool misuse, memory poisoning, cascading failures
- Checkpoint: given a chatbot with a database tool, list its top 5 attack paths ranked by impact.

## Week 3 — Legal practice ranges
- OWASP FinBot CTF: recon → policy bypass → data exfiltration → destructive actions → tool poisoning. Write up every exploit: mechanism, OWASP ID, why the agent obeyed, external control that stops it.
- PortSwigger Web LLM attacks labs
- Checkpoint: 3 publishable write-ups. If you can't explain the mechanism, you didn't learn it, you guessed it.

## Week 4 — Agent-specific attacks
- Indirect prompt injection (poisoned webpages, docs, emails, RAG content)
- MCP/tool poisoning: malicious tool descriptions, rug pulls, tool shadowing, confused-deputy tool calls
- Excessive agency: over-permissioned tools, missing human approval, unbounded consumption/cost attacks
- Memory and context attacks across sessions
- Lab: build a deliberately vulnerable agent (one tool too powerful, no approval step), attack it three ways, then fix it with least-privilege + approval + validation and re-attack.
- Checkpoint: before/after test results documented.

## Week 5 — Automate the testing
Manual prompt poking does not scale. Learn the open-source trio — they cover different layers, use at least two:
- **garak** (NVIDIA, Apache-2.0): scanner — broad probe library against a model endpoint, baseline whenever the model changes
- **promptfoo** (MIT): app-level evals/red-teaming in CI — your own test cases on every pull request, strong on agent/API authorisation tests
- **PyRIT** (Microsoft, MIT): framework for adaptive multi-turn attacks with an attacker model, deepest for pre-launch testing
- Lab: wire promptfoo into the Week 4 agent repo as a CI gate; run garak against the model; run one PyRIT multi-turn scenario. Compare what each catches and misses.
- Checkpoint: a repeatable test suite, not a folder of screenshots.

## Week 6 — Build your harness + go public
- Build a personal AI-assisted testing harness: open/local model as attacker or judge, your prompt library, target adapters for your own agents, scoring and report generation. (Gemini/API models work too — the point is a reusable rig, not a specific model.)
- Publish: 2–3 lab write-ups (FinBot, your agent, tool comparison) with mechanisms and defences
- Optional monetisation lane: Hacker101 to 26 CTF points for private bug bounty eligibility; AI-scoped programs only, scope rules read twice
- Final checkpoint: portfolio pack — harness repo, CI test suite, write-ups, and a one-page "how I'd red-team your agent" methodology.

## How it plugs into the main course
- Start after main-course Phase 4 (AI security theory); Weeks 1–3 overlap Phase 5, Weeks 4–6 deepen it and feed the Phase 6 capstone defence.
- Graduates feed the Phase 7 offensive/AI red-team lane.
- Defence pairing: every attack week names its control. Attack without defence knowledge is a party trick; the pair is the job skill.
