# Capstone Submission Checklist

**Applied Agentic AI · Arizona State University (ASU) × Thunderbird School of Global Management**
**Pro-Code program**

Your capstone is complete only when **all 5 deliverables** below are in place. Tick every box before you submit.

---

## Eligibility

| ✅ Eligible | ❌ Not eligible |
|---|---|
| All 5 required deliverables are submitted, **and** the capstone is successfully completed by the cohort deadline or within the **14-day grace period**. | Any of the 5 deliverables is missing, **or** the capstone is not successfully completed, **or** it is submitted more than **14 calendar days** after the cohort deadline. |

---

## The 5 Required Deliverables

### 01 · GitHub repository: complete source code

- [ ] The repo is public, or private with the evaluator added as a collaborator.
- [ ] It contains all source code, not just snippets or notebooks.
- [ ] It includes data, knowledge-base files or sample inputs needed to run the project.
- [ ] `requirements.txt` (or `pyproject.toml`) lists every dependency.
- [ ] `.env.example` lists every environment variable, with placeholder values only.
- [ ] **No `.env` file, API keys, tokens or service-account files are committed** (check your git history too).
- [ ] `.gitignore` excludes `.env`, virtual environments, large data and local databases.
- [ ] A fresh clone runs by following the README setup steps.

### 02 · Working application deployment

- [ ] The app is deployed and evaluators can open it at a public URL.
- [ ] The live URL is at the top of the README.
- [ ] All main flows work on the deployed version.
- [ ] Any test inputs or credentials evaluators need are listed in the README.
- [ ] The app stays online until grading is complete.

### 03 · README: overview, problem statement and setup instructions

- [ ] Project overview (what it does, key features).
- [ ] Problem statement (who has the problem and why it matters).
- [ ] Step-by-step setup instructions (prerequisites, install, environment variables, data prep, run, test).
- [ ] Usage examples or screenshots.
- [ ] Links to the live app, demo video and architecture docs.

### 04 · Agent architecture diagram & documentation

- [ ] An architecture diagram showing every agent, the orchestrator, tools/APIs, data stores and UI.
- [ ] Agent roles: what each agent is responsible for, and its inputs, outputs and tools.
- [ ] Orchestration: the pattern used (router, supervisor, pipeline, A2A) and how routing decisions are made.
- [ ] Workflows: at least 2–3 end-to-end flows, including one error or edge case.

### 05 · Technology stack table

- [ ] A table listing every framework, LLM, API and database.
- [ ] Each row states the **purpose** of that technology in *your* project.

---

## Also Check Your Problem Statement

Each capstone has its own functional requirements. Re-read your problem statement and grading rubric, and confirm the core items below.

| Project | Core requirements to double-check |
|---|---|
| **1 · Finnie: AI Finance Assistant** | 6 specialist agents · LangGraph/CrewAI routing · RAG over 50–100 articles with source attribution · live market data with caching and fallbacks · multi-tab web UI · education-vs-advice disclaimers |
| **2 · ContentBlitz: Content Marketing** | 6 agents · LLM router (initial and post-research routing) · web research with citations · SEO blog · LinkedIn post · image generation with fallback chain |
| **3 · Call Center Intelligence** | 7-stage LangGraph pipeline · injection detection and PII redaction · deterministic QA scoring · PDF and JSON reports · SQLite persistence and audit log · multi-provider LLM factory · 100+ passing tests · Dockerfile |
| **4 · Multi-Agent Customer Support** | Supervisor plus Music Catalog and Invoice agents · identity verification with human-in-the-loop · preference memory · parameterized SQL only · anti-hallucination rules · tests · Dockerfile · Python 3.12 |
| **5 · SmartDesk AI: IT & HR Help Desk** | RAG over a 30–50 entry KB with deliberate gaps · escalation logic · ticket creation with confirmation · ticket status check · KB files in the repo |
| **6 · Multi-Agent Creative Studio** | Creative Director plus 5 specialists · A2A communication · real image generation · Critic quality gate with revision loop · Cloud Run and Agent Engine deploy scripts plus teardown |
| **Own project** | Multi-agent design of comparable complexity, approved with your instructor |

---

## Demo Video

The program also asks for a short demo video (5–10 minutes for most projects; 3–5 minutes for SmartDesk). Show each main flow working, including at least one error or edge case, and link it in your README.

---

## Final Check Before You Submit

- [ ] All 5 deliverables are ticked above.
- [ ] `README_TEMPLATE.md` has replaced `README.md` (`mv README_TEMPLATE.md README.md`).
- [ ] All `[placeholders]` are filled in and the template's guidance comments are removed.
- [ ] The `docs/examples/` folder is deleted.
- [ ] Submitted before the cohort deadline or within the 14-day grace period.
