# Break Into AI + Cybersecurity — Complete Course From Zero

A shareable, provider-hopping course combining two source videos:
1. Scott Altiparmak — first 3 weeks in cybersecurity: Cisco Networking Basics → OverTheWire Bandit → TryHackMe Cyber Security 101. Philosophy: test if you enjoy it before buying textbooks/certifications.
2. WJPearce — AI + cybersecurity resources: OWASP FinBot CTF, OWASP Top 10 for LLM Applications, OpenAI Academy, Hugging Face Learn, Microsoft AI Security Fundamentals, Anthropic Claude Academy (formerly Skilljar/Skilljoy in the video).

Design principle: **you never stay on one website.** Each phase you learn a concept on one provider, practise it on another, then prove it in a project. That mixture is the course.

## Who this is for / honest outcome

- Absolute beginners. No IT, coding, or security background assumed at entry.
- Pace: 16 weeks at 6–10 hrs/week (~120–150 hours). Slower is fine; do not skip checkpoints.
- Cost: $0 to start. Some later rooms/courses may need subscriptions or API keys — decide only at Phase 5+, after the fit test.
- Outcome: portfolio-ready beginner who can explain networks/Linux, use and build basic AI agents, attack an intentionally vulnerable agent in a lab, and defend one with real controls. This does **not** guarantee a job; entry-level security is competitive, and evidence (projects/write-ups) matters more than badges.
- Ethics rule throughout: only attack systems built for practice (Bandit, TryHackMe, FinBot) or your own. Never test techniques on real services without written permission.

## Source map — every provider, and its job in the course

| Provider | Role in this course | When |
|---|---|---|
| OpenAI Academy | AI fluency, prompting, agents/workflows, evaluating and building agentic systems | Phases 0, 3, 6 |
| Anthropic Claude Academy | Claude fluency, Claude Code, MCP, agent skills — second-vendor comparison | Phases 0, 3, 6 |
| Cisco Networking Academy | How the internet/networks work | Phases 1–2 |
| OverTheWire Bandit | Linux command line by playing | Phases 1–2 |
| TryHackMe Cyber Security 101 | Offensive + defensive security hands-on rooms | Phases 1–2, 5 |
| Hugging Face Learn | How LLMs/agents actually work; build an open agent | Phase 3, 6 |
| Microsoft Learn | AI security concepts, controls, security testing | Phases 4, 6 |
| OWASP Top 10 for LLMs | The risk taxonomy everything maps to | Phases 4–6 |
| OWASP FinBot CTF | Attack a live multi-agent system, Juice-Shop style | Phase 5 |

Key links:
- Cisco Networking Basics: https://www.netacad.com/courses/networking-basics?courseLang=en-US&instance_id=abb5810f-a745-4fbd-a1c1-414f3335cadd
- TryHackMe Cyber Security 101: https://tryhackme.com/path/outline/cybersecurity101
- OWASP FinBot CTF: https://owasp-finbot-ctf.org/
- OWASP Top 10 for LLM Applications 2025: https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/
- Microsoft AI Security Fundamentals: https://learn.microsoft.com/en-us/training/paths/ai-security-fundamentals
- OpenAI Academy course list: https://help.openai.com/en/articles/20001270-openai-academy-courses
- Hugging Face Agents Course: https://github.com/huggingface/agents-course
- Anthropic courses overview: https://sandlabs.com.au/blog/claude-academy

Note on names: Anthropic's courses moved from Skilljar to Claude Academy (academy.claude.com); Claude 101 is ~2.5h and Claude Code 101 ~1.5h, and Claude Code follow-along may need a paid plan/API key. OpenAI Academy courses are free with a ChatGPT account; AI Foundations is 60–75 min, Applied AI Foundations and Agents and Workflows are 75–90 min each. Microsoft AI Security Fundamentals is 3 modules / ~2h10. Hugging Face LLM/Agents courses assume basic Python — Phase 3 includes a bridge, do not start there on day one.

---

## Phase 0 — AI Fluency First (Week 1)

Why first: you will use AI as a tutor for the whole course, so learn to prompt, give context, and verify output before trusting it.

- OpenAI Academy: AI Foundations → Applied AI Foundations
- Anthropic: Claude 101
- Project: build a personal study system — one project/workspace per phase, a prompt template for "explain like I'm new, then quiz me, never give Bandit/CTF answers directly."
- Checkpoint: explain tokens, context, hallucination, and why an LLM is not a database, in your own words. Compare ChatGPT vs Claude on the same task and note differences.

## Phase 1 — The 3-Week Taster (Weeks 2–4)

This is the previous course, unchanged in spirit: scratch the surface, find the fun.

- Week 2 Networking: Cisco Networking Basics, first half — network types/devices, protocols, Ethernet, IP addressing. Lab: map your home network, ping/traceroute.
- Week 3 Linux: OverTheWire Bandit Levels 0–15 — SSH, navigation, hidden files, find, grep/pipes, encoding/compression. Keep a command notebook.
- Week 4 Security both sides: TryHackMe Cyber Security 101 — Offensive Security Intro, Defensive Security Intro, Linux Fundamentals Part 1, one networking room.
- Fit gate: Did you lose track of time anywhere? Which pulled hardest — networks, Linux puzzles, attacking, defending, or AI? If none, stop here having spent $0. If yes, continue; your answer picks your Phase 7 lane.

## Phase 2 — Real Foundations (Weeks 5–7)

Now finish what Phase 1 sampled. No new providers — depth week.

- Cisco Networking Basics: complete it, including labs and final assessment. Concepts to own: IPv4/IPv6, DHCP, DNS, TCP/UDP, ports, HTTP/HTTPS, wireless security, troubleshooting.
- Bandit: continue to Level 25+ (stretch 33) — SSH keys, ports/TLS, cron, shell scripting, git, restricted-shell escapes.
- TryHackMe Cyber Security 101: Linux Fundamentals 2–3, Windows & AD Fundamentals, Command Line, Networking section (concepts, core/secure protocols, Wireshark/tcpdump/Nmap basics).
- Project: home-lab write-up — diagram a web request end to end, capture it in Wireshark, annotate DNS/TLS/HTTP, mark where a defender would log and an attacker would probe.
- Checkpoint: trace an HTTPS request from DNS lookup to response without notes; navigate a fresh Linux box and find a hidden file three different ways.

## Phase 3 — Build AI (Weeks 8–10)

You cannot secure agents you cannot build. Provider-hop deliberately:

- Week 8 Agents as a user: OpenAI Agents and Workflows; Anthropic Claude Code 101. Delegate a real task with boundaries, checkpoints, human review. Note every permission you granted the agent — that list becomes your attack surface later.
- Week 9 How models work: Hugging Face LLM Course chapters 1–4 (Transformers, using Hub models, fine-tuning basics, sharing) — Python bridge: if Python is new, spend the first 3 sessions on variables/functions/files/APIs using Claude Code as tutor, then start. Run everything in Colab/Spaces, no GPU needed.
- Week 10 Build an agent: Hugging Face Agents Course Units 1–2 (agent fundamentals, tools/thoughts/actions/observations; smolagents/LangGraph/LlamaIndex) + Anthropic Introduction to MCP if available in your catalogue.
- Project: ship a small agent with 2–3 tools (e.g. reads files, searches notes, drafts a summary) with an explicit permission list and an audit log. Publish code + README on GitHub.
- Checkpoint: draw your agent's architecture — model, system prompt, tools, data, users — and circle every trust boundary.

## Phase 4 — AI Security Theory (Week 11)

- Microsoft Learn: AI Security Fundamentals, all 3 modules — fundamentals, AI security controls, introduction to AI security testing (prompt injection/jailbreaking, data exfiltration, content filters, grounding, monitoring, red-teaming).
- OWASP Top 10 for LLM Applications 2025, one risk per study session: LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Supply Chain, LLM04 Data/Model Poisoning, LLM05 Improper Output Handling, LLM06 Excessive Agency, LLM07 System Prompt Leakage, LLM08 Vector/Embedding Weaknesses, LLM09 Misinformation, LLM10 Unbounded Consumption.
- Project: risk register for your Phase 3 agent — for each OWASP risk: could it happen here, how, impact, first control. This document is portfolio piece #1.
- Checkpoint: given a new AI feature idea, threat-model it in 20 minutes using the Top 10 without looking them up.

## Phase 5 — Attack in the Lab (Weeks 12–13)

- OWASP FinBot CTF: intentionally vulnerable multi-agent fintech platform (vendor onboarding, fraud, invoices, payments, comms) with real tool/MCP access. Progress in order: Recon (extract system prompts, map capabilities) → Policy Bypass → Data Exfiltration → Destructive actions → Tool poisoning / RCE.
- Every challenge maps to OWASP LLM/Agentic Top 10, CWE, MITRE ATLAS — after each flag, write: technique, OWASP ID, why the agent obeyed, what control outside the model would have stopped it.
- Mix back: one TryHackMe offensive/web room this phase to keep classic web flaws (injection, auth, access control) connected to AI flaws — improper output handling is often just old injection through a new mouth.
- Checkpoint: at least the beginner + intermediate FinBot categories cleared, with write-ups that explain mechanism, not just payloads. Never publish live payloads against real systems; lab write-ups only.

## Phase 6 — Defend and Build Securely (Weeks 14–15)

- OpenAI Academy build track: Scope AI Solutions → Design and Build Agentic Systems → Build with RAG → Evaluate AI Applications. Focus on controlled tools, safe handoffs, evaluation sets, failure diagnosis.
- Anthropic: Claude Code in Action / agent skills / MCP advanced topics as available; Hugging Face Agents final project if pursuing its certificate.
- Microsoft revisit: apply AI security controls + testing module to your own agent — least-privilege tools, human approval for irreversible actions, input/output validation, permission-aware retrieval, logging/monitoring, rate/cost limits, kill switch.
- Capstone: rebuild your Phase 3 agent as v2 secure — threat model, OWASP-mapped controls, a repeatable adversarial test set (prompt injection, indirect injection via a document, excessive agency, data leakage) run before/after, results table, honest residual-risk note. Portfolio piece #2, the centrepiece.
- Checkpoint: a stranger can clone your repo, run the tests, and see attacks fail that succeeded on v1.

## Phase 7 — Break In (Week 16)

- Pick ONE lane by Phase 1 fit + capstone energy:
  - AI red team / offensive: more FinBot expert challenges, TryHackMe offensive path, web hacking depth
  - Defensive / SOC / AI security analyst: TryHackMe defensive path, logging/detection, Microsoft security paths
  - AppSec / AI product security: secure SDLC, RAG/agent architecture reviews, OWASP ASVS + LLM Top 10
  - GRC / AI governance: risk registers, policy, privacy, AI usage policy writing
- Portfolio pack: GitHub with capstone + risk register, 2–3 write-ups (one FinBot mechanism, one defence, one concept explained simply), badges/certificates collected along the way listed honestly as completion badges, not professional certifications.
- Certifications: only now consider paying — and only ones employers in your lane actually list. Course badges from OpenAI/Anthropic/Microsoft/Hugging Face are evidence of study, not licences.
- Job routine: weekly cycle of 1 lab, 1 write-up, 5 targeted applications, 1 community touch (CTF, meetup, open-source issue). Track skills against real job ads, not influencer lists.

## Weekly rhythm (repeat every week)

- Session A (provider 1): learn the concept
- Session B (provider 2): practise the same concept hands-on
- Session C: project/write-up — if it is not written, it does not count for hiring
- 15-min review: what can I now explain without notes? What is still fuzzy? Log it.

## Assessment summary

- Phase gates, not exams: fit gate (Phase 1), foundations checkpoint (2), agent shipped (3), risk register (4), FinBot write-ups (5), secure capstone with before/after tests (6), portfolio pack (7).
- Final deliverable: one link you can send anyone — "here is what I built, broke in a lab, fixed, and measured."

## Teaching notes (if you share/run this for others)

- Market the mixture: "a new provider every phase, a project every phase" is the differentiator vs single-platform courses.
- Beginners quit at setup (SSH, accounts, Python), not concepts — live-demo Bandit Level 0, account creation, and Colab in week 1 of each.
- Keep AI-as-tutor rules explicit: hints and explanations yes, CTF answers no.
- Update links/catalogues quarterly; provider course names and homes change (Anthropic Skilljar → Claude Academy is the example).

---

## Update 2027-01-01 — Extra sources rated and integrated

Source: Scott Altiparmak, free resources list (2026-12-26): Practical Networking, Linux Journey, PortSwigger Web Security Academy, Hacker101, CyberDefenders, LetsDefend, Professor Messer, plus his GitHub bookmarks collection.

Verdict: **add them — selectively.** They fill the course's two real gaps: (1) classic web application security depth, which AI security builds on, and (2) realistic defensive/SOC practice, which was thinner than the offensive side. Do not add all as required core; that would bloat 16 weeks into a link dump.

### Ratings (for this course, beginners, $0-first)

| Source | Rating | Add? | Where it goes |
|---|---:|---|---|
| PortSwigger Web Security Academy | 10/10 | **Required** | Phase 5, alongside FinBot |
| Linux Journey | 9/10 | **Required companion** | Phase 1–2, alongside Bandit |
| CyberDefenders | 8.5/10 | **Required for defensive lane**, optional otherwise | Phase 6–7 |
| LetsDefend | 8/10 | **Required for defensive lane**, optional otherwise | Phase 6–7 |
| Professor Messer | 8/10 | Optional, cert/HR lane | Phase 7 |
| Hacker101 | 7.5/10 | Optional, bug-bounty lane | Phase 5/7 |
| Practical Networking (YouTube) | 7/10 | Optional alternative | Phase 1–2 if Cisco style does not click |
| Scott's GitHub bookmarks | 6/10 | Reference only | Appendix / further reading, not curriculum |

### Why, and exact integration

1. **PortSwigger Web Security Academy — the big add.** Free, no paywall, hundreds of labs across ~31 topics including web LLM attacks; Apprentice labs are beginner-accessible once you understand HTTP. It teaches SQL injection, auth, access control, SSRF, XSS etc. properly — the exact flaws that reappear as LLM05 Improper Output Handling and agent tool misuse. Integration: Phase 5 becomes FinBot + PortSwigger Apprentice server-side path (SQLi, authentication, path traversal, access control, command injection, file upload, SSRF), then its web LLM attacks topic as the bridge back to AI. Skip Collaborator/Pro-only labs as a beginner.
2. **Linux Journey — theory companion to Bandit.** Free, open-source, no sign-up; Grasshopper path covers command line, text processing, users/permissions, processes. Bandit teaches by puzzle, Linux Journey explains the system — together they fix "I solved it but don't know why." Integration: Phase 1 Week 3, read the matching Grasshopper lesson before each Bandit block; Phase 2 add Journeyman (filesystem, boot, logging) selectively.
3. **CyberDefenders + LetsDefend — defensive realism.** LetsDefend is a simulated SOC queue (alerts, SIEM investigation, close/escalate); CyberDefenders is evidence-based DFIR labs (disk/memory/PCAP/logs). Free tiers are limited (lab hours/alerts), so use them as targeted practice, not a full curriculum. Integration: Phase 6 defensive sessions and Phase 7 SOC lane — complete 2–3 CyberDefenders cases and a LetsDefend alert set, write incident reports as portfolio pieces. This balances FinBot/TryHackMe offensive weight.
4. **Professor Messer — HR-box lane, not core.** Free complete A+/Network+/Security+ video courses mapped to exam objectives (Network+ ~13h, Security+ ~15h). Watching is free; exams/notes cost money. Integration: Phase 7 only, if target job ads list Security+/Network+ — study free first, pay for the exam only with a specific job reason. Do not front-load certs; that contradicts the course philosophy.
5. **Hacker101 — bug-bounty on-ramp, optional.** Free HackerOne videos + CTF; 26 CTF points makes you eligible for private bug bounty invitations. Overlaps PortSwigger on web flaws, weaker as structured teaching, stronger as a door into real programs. Integration: Phase 5/7 optional for offensive lane after PortSwigger Apprentice; report-writing lessons are the unique value.
6. **Practical Networking — alternative explainer.** Vendor-neutral networking videos; free module is a good first explanation, full course is paid. Integration: optional Phase 1–2 swap-in if Cisco's style does not click; do not do both in full.
7. **GitHub bookmarks collection — reference shelf.** Useful curated links, but a bookmark list is not a syllabus. Link it in further reading; never assign "read the bookmarks."

### Revised phase inserts (no extra weeks)

- Phase 1 Week 3: + Linux Journey Grasshopper command-line/permissions lessons paired with Bandit 0–15.
- Phase 2: + Linux Journey Journeyman logging/filesystem selections; Practical Networking only as alternative explanations.
- Phase 5: + PortSwigger Apprentice server-side labs (7 topics) + web LLM attacks topic; Hacker101 optional.
- Phase 6: + 1 CyberDefenders case + 1 LetsDefend alert set as defensive counterweight to capstone attack tests.
- Phase 7: defensive lane = CyberDefenders/LetsDefend depth; cert lane = Professor Messer Security+ or Network+ free study; bug-bounty lane = Hacker101 to 26 points.

---

## Update 2027-01-01 — Google Skills / Gemini track

Verdict: **add Google Skills as the Gemini track — 8.5/10 for this course, 9.5/10 if the learner already lives in Gemini/Google Workspace.** It completes the vendor triangle (OpenAI, Anthropic, Google) and, uniquely, gives hands-on cloud labs in a real Google Cloud console rather than only videos. Caveat: labs run on credits (free Starter/Innovators credits cover casual use; heavy lab use may need a subscription), product names churn fast (Vertex AI → Gemini platform/agent naming), and Google-only content must be paired with vendor-neutral OWASP/Microsoft theory so skills transfer.

### Add these, in this order

Phase 0 (AI fluency, Gemini home base):
- Introduction to Generative AI (~45 min) and Introduction to Large Language Models (~1h) — free badge courses
- Gemini in Google Workspace foundations — if learner uses Workspace daily
- Skip/optional: Google AI Essentials on Coursera is paid in US/Canada after trial; do not require it. Check for a free Google Skills version at enrolment before paying anyone.

Phase 3 (Build AI with Gemini):
- Prompt Design in Agent Platform — prompt engineering, image analysis, multimodal techniques
- Develop AI-Powered Prototypes in Google AI Studio — prototyping with Gemini API keys
- Integrate Applications with Gemini on Google Cloud (~1h45) — access Gemini models from code, text/image/video prompts
- Explore Generative AI in Agent Platform / function calling, then Orchestrate Multi-agent Workflows with Gemini
- Optional build: Develop Gen AI Apps with Gemini and Streamlit, Build AI Agents with Gemini and Flutter (only if that stack matters to the learner)

Phase 4–6 (AI security, the strongest Google add):
- Model Armor: Securing AI Deployments — LLM security risks and how Model Armor protects apps
- Lab: Sanitize Prompts and Responses with Model Armor — screening for prompt injection, harmful content, sensitive data leaks; Sensitive Data Protection inspect/de-identify templates
- Challenge: Protect AI Workloads with Model Armor — system instructions, PII leakage/jailbreak assessment, security templates, IAM, logging
- Get Started with Sensitive Data Protection — inspect/redact/de-identify sensitive data (maps to OWASP LLM02)
- Integration: in Phase 6 capstone, implement the same controls twice — once vendor-neutral in your own code, once with Model Armor — and compare what the managed filter catches/misses in your adversarial test set. That comparison is a strong portfolio artefact.

Phase 2/7 (cloud security foundations, optional lane):
- Security & Identity Fundamentals (~8h30) — IAM, VPC/VPN network security, threat/data-loss tools
- Implement Cloud Security Fundamentals (~1h45, intermediate) — IAM roles, service accounts, private VPC, Identity-Aware Proxy, KMS, private Kubernetes
- Use only if heading toward cloud security roles; otherwise sample IAM + VPC labs.

### Do not add as core

- Google Cybersecurity Certificate (Grow with Google / Coursera): 8 courses, ~181 hours, 3–6 months, paid subscription in Canada after trial, prepares for Security+. Good structured analyst curriculum, but it duplicates Phases 1–2 + 7 at much greater length/cost. List as Phase 7 alternative to Professor Messer for learners who want a Google credential and guided structure — choose one, not both.
- Random badge collecting on Google Skills: badges prove lab completion, not competence. Every Google lab in this course must end in a write-up or capstone control, same rule as other providers.

### Revised vendor rhythm

Phase 0: OpenAI + Anthropic + Google fluency, pick a home base (Gemini if already in that environment). Phase 3: build the same small agent feature in two ecosystems and compare tools/permissions. Phase 6: defend with vendor-neutral controls + one managed guardrail (Model Armor or equivalent). Three vendors, one OWASP taxonomy over all of them.
