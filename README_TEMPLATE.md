<!--
  CAPSTONE README TEMPLATE (Deliverable 03)
  Applied Agentic AI, ASU x Thunderbird School of Global Management
  Pro-Code program

  How to use this file:
  1. Replace README.md with this file:  mv README_TEMPLATE.md README.md
  2. Replace every [placeholder] in square brackets with your own content.
  3. Delete these guidance comments before you submit.
  4. Keep every section heading. Evaluators use them to find each
     deliverable. If a section doesn't apply, write "Not applicable"
     and one line explaining why.
  5. See docs/examples/SAMPLE_README_Finnie.md for a filled-in example.
-->

# [Project Name]

> [One sentence: what your system does and who it is for.]

| Item | Details |
|---|---|
| **Program** | Pro-Code |
| **Capstone project** | [e.g., Project 1 – Finnie: AI Finance Assistant / Own project] |
| **Learner** | [Your full name] · [Cohort] |
| **Live application** | [https://your-deployed-app-url] |
| **Demo video** | [https://link-to-demo-video] |
| **Architecture docs** | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) |

---

## 1. Project Overview

<!-- 3–5 sentences. What did you build, what are its main capabilities,
     and what makes it agentic (multiple agents, tools, routing, memory)? -->

[Overview]

**Key features**

- [Feature 1, e.g., "Router classifies each question and sends it to one of 6 specialist agents"]
- [Feature 2]
- [Feature 3]
- [Feature 4]

---

## 2. Problem Statement

<!-- Who has the problem, what it costs them today, and why an
     agentic AI system is a good fit. Use your capstone's problem
     statement as a starting point, but write it in your own words. -->

**The problem:** [Describe the user and their pain point.]

**Why it matters:** [Cost, time, risk or scale of the problem.]

**Our approach:** [How your multi-agent system solves it, in 2–3 sentences.]

**Scope:** [What is in scope and what you deliberately left out.]

---

## 3. Architecture at a Glance

<!-- Keep a simple diagram here. The full diagram, agent roles,
     orchestration and workflows go in docs/ARCHITECTURE.md (Deliverable 04).
     GitHub renders Mermaid diagrams automatically. -->

```mermaid
flowchart LR
    U[User] --> UI[Web UI]
    UI --> O[Orchestrator / Router]
    O --> A1[Agent 1]
    O --> A2[Agent 2]
    O --> A3[Agent 3]
    A1 --> T1[(Knowledge base / Vector DB)]
    A2 --> T2[External API]
    A3 --> T3[(Database)]
    A1 & A2 & A3 --> O
    O --> UI
```

Full details: **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)**

---

## 4. Technology Stack

<!-- Deliverable 05. List EVERY framework, LLM, API and database you use,
     and the PURPOSE of each. Evaluators check the "Purpose" column, so
     say what the technology does in YOUR system, not what it is in general. -->

| Layer | Technology | Version | Purpose in this project |
|---|---|---|---|
| Agent framework | [e.g., LangGraph] | [x.y] | [e.g., Orchestrates routing between agents and manages shared state] |
| LLM (primary) | [e.g., OpenAI GPT-4o] | [model id] | [e.g., Powers reasoning and response generation for all agents] |
| LLM (fallback) | [e.g., Gemini 2.0 Flash] | [model id] | [e.g., Used automatically if the primary LLM fails] |
| Embeddings | [e.g., all-MiniLM-L6-v2] | [x.y] | [e.g., Converts KB articles into vectors for retrieval] |
| Vector database | [e.g., FAISS] | [x.y] | [e.g., Stores and searches knowledge-base embeddings] |
| Database | [e.g., SQLite + SQLAlchemy] | [x.y] | [e.g., Persists sessions, results and audit logs] |
| External API | [e.g., Alpha Vantage] | – | [e.g., Live market quotes, cached for 30 min] |
| External API | [e.g., Tavily] | – | [e.g., Web/news search with sources] |
| UI | [e.g., Streamlit] | [x.y] | [e.g., Chat interface with tabs] |
| Deployment | [e.g., Hugging Face Spaces] | – | [e.g., Hosts the live app for evaluators] |
| Observability | [e.g., LangSmith] *(optional)* | – | [e.g., Traces agent calls and latency] |
| Testing | [e.g., pytest] | [x.y] | [e.g., Unit and integration tests] |

<!-- Add or remove rows as needed. Delete rows you don't use. -->

---

## 5. Repository Structure

<!-- Update this tree to match your actual repo. Follow the structure
     required by your problem statement if it prescribes one. -->

```
.
├── app.py                  # Entry point – starts the application
├── src/
│   ├── agents/             # One module per agent
│   ├── workflow/           # Orchestration graph, routing, state
│   ├── tools/              # API clients and tool functions
│   ├── rag/                # Ingestion, chunking, retrieval
│   ├── ui/                 # Web interface
│   └── core/               # Config, logging, LLM factory, shared utils
├── data/                   # Knowledge base / sample data (no secrets)
├── tests/
│   ├── unit/
│   └── integration/
├── docs/
│   ├── ARCHITECTURE.md     # Deliverable 04
│   ├── DEPLOYMENT.md       # How the live app is deployed
│   └── images/             # Exported diagrams and screenshots
├── .env.example            # All environment variables (no real values)
├── requirements.txt
├── Dockerfile              # Optional unless your project requires it
└── README.md
```

---

## 6. Setup Instructions

<!-- A reviewer should be able to clone and run your project by following
     ONLY this section. Test it yourself on a fresh clone before submitting. -->

### 6.1 Prerequisites

- Python [3.11 / 3.12] <!-- Projects 3 & 4: do not use 3.13 -->
- [Other tools, e.g., Docker, gcloud CLI, ffmpeg]
- API keys for: [list services]

### 6.2 Installation

```bash
git clone https://github.com/[your-username]/[your-repo].git
cd [your-repo]

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### 6.3 Environment Variables

```bash
cp .env.example .env
# then open .env and fill in your own values
```

| Variable | Required | Description |
|---|---|---|
| `OPENAI_API_KEY` | Yes | [Purpose] |
| `LLM_MODEL` | No | [Model name, default `...`] |
| `[OTHER_KEY]` | [Yes/No] | [Purpose] |

> ⚠️ Never commit your `.env` file or any API key. Only `.env.example` goes into the repo.

### 6.4 Prepare Data / Knowledge Base

<!-- How to build the vector index, load the database or download
     sample data. Write "Not applicable" if your project has none. -->

```bash
python -m src.rag.ingest        # example
```

### 6.5 Run the Application

```bash
python app.py
# open http://localhost:[port]
```

### 6.6 Run Tests

```bash
pytest tests/ -v
```

---

## 7. Usage Examples

<!-- Show 3–5 real interactions that exercise different agents/flows.
     Add screenshots in docs/images/ and link them here. -->

**Example 1 – [Flow name]**

> **User:** [Input]
>
> **System:** [Summarized output, which agent handled it]

<!-- Add a screenshot: save it in docs/images/ and embed it like this:
     ![Chat screen](docs/images/chat.png) -->

**Example 2 – [Flow name]**

> **User:** [Input]
>
> **System:** [Output]

**Example 3 – [Error/edge case, e.g., out-of-scope question or API failure]**

> **User:** [Input]
>
> **System:** [How the system handled it gracefully]

---

## 8. Deployment

<!-- Deliverable 02. Where the app is hosted and how evaluators access it. -->

- **Live URL:** [https://your-deployed-app-url]
- **Platform:** [e.g., Hugging Face Spaces / Streamlit Community Cloud / Google Cloud Run]
- **How to access:** [Any login, test credentials or sample inputs evaluators need, e.g., "Use customer ID 5 to test identity verification"]
- **Deployment steps:** see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)

---

## 9. Testing & Evaluation

- **Test coverage:** [e.g., 42 tests, 81% coverage]
- **What is tested:** [Agents, routing, tools, error handling, security]
- **Evaluation results (optional):** [e.g., Ragas faithfulness 0.87, avg latency 3.2 s]

---

## 10. Error Handling & Safeguards

<!-- How your system behaves when things go wrong. -->

- [e.g., API rate limits → cached results and mock-data fallback]
- [e.g., LLM failure → retry with backoff, then fallback provider]
- [e.g., Out-of-scope questions → polite refusal]
- [e.g., Hallucination guardrails → answers grounded only in retrieved context]
- [e.g., Secrets → loaded from environment variables only]

---

## 11. Troubleshooting

| Problem | Fix |
|---|---|
| [e.g., `ImportError: audioop`] | [e.g., Use Python 3.12, not 3.13] |
| [e.g., API returns 429] | [e.g., Wait 60 s; app falls back to cached data] |

---

## 12. Limitations & Future Work

- **Known limitations:** [Be honest – evaluators value this.]
- **Future improvements:** [What you'd add next.]

---

## 13. Acknowledgements

- Capstone problem statement provided by the Applied Agentic AI program (ASU × Thunderbird School of Global Management).
- [Datasets, libraries or references you used.]
