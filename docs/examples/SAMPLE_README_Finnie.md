> **📘 Illustrative example.** This is a sample of a completed README for Project 1 (Finnie). The names, links and numbers are made up to show the expected level of detail. Write your own README about your own project, and don't copy this content.

---

# Finnie: AI Finance Assistant

> A multi-agent tutor that helps first-time investors understand financial concepts, analyse their portfolio and plan savings goals, without giving financial advice.

| | |
|---|---|
| **Capstone project** | Project 1 – Finnie: AI Finance Assistant |
| **Learner** | Jane Doe · Cohort 7 |
| **Live application** | https://huggingface.co/spaces/janedoe/finnie *(example)* |
| **Demo video** | https://youtu.be/example *(example)* |
| **Architecture docs** | [docs/ARCHITECTURE.md](../ARCHITECTURE.md) |

---

## 1. Project Overview

Finnie is a conversational finance tutor for beginners. A LangGraph router reads each question and sends it to one of six specialist agents: Finance Q&A, Portfolio Analysis, Market Analysis, Goal Planning, News Synthesizer or Tax Education. Answers are grounded in an 80-article knowledge base with source links, and live market data comes from Alpha Vantage with caching and mock fallbacks.

**Key features**

- Router sends each question to one of 6 specialist agents, keeping context across turns.
- RAG over 80 curated articles, with a source cited on every answer.
- Portfolio upload (CSV) with diversification and risk metrics, plus charts.
- Live quotes with a 30-minute cache and mock data when the API limit is reached.
- Every response separates education from advice and includes a disclaimer.

---

## 2. Problem Statement

**The problem:** Many adults want to start investing but are put off by jargon, too many choices and fear of mistakes. Human advisors are expensive for beginners, and robo-advisors recommend products without teaching the concepts.

**Why it matters:** Money left in low-yield savings loses value over time, and beginners lack an affordable, patient way to learn.

**Our approach:** A chat interface backed by specialist agents that explain concepts in plain language, apply them to the user's own portfolio and goals, and cite trusted sources.

**Scope:** Education and analysis only. No trade execution and no personalised investment or tax advice.

---

## 3. Architecture at a Glance

```mermaid
flowchart LR
    U[User] --> UI[Streamlit UI]
    UI --> R{LangGraph Router}
    R --> QA[Finance Q&A]
    R --> PA[Portfolio Analysis]
    R --> MA[Market Analysis]
    R --> GP[Goal Planning]
    R --> NS[News Synthesizer]
    R --> TX[Tax Education]
    QA & TX --> KB[(FAISS knowledge base)]
    MA --> AV[Alpha Vantage + cache]
    NS --> TV[Tavily news search]
    QA & PA & MA & GP & NS & TX --> UI
```

Full details: [docs/ARCHITECTURE.md](../ARCHITECTURE.md)

---

## 4. Technology Stack

| Layer | Technology | Version | Purpose in this project |
|---|---|---|---|
| Agent framework | LangGraph | 0.2.x | Router graph that classifies intent, dispatches to agents and keeps conversation state |
| LLM framework | LangChain | 0.3.x | Prompt templates, tool wrappers and retriever interface |
| LLM (primary) | OpenAI GPT-4o-mini | – | Reasoning and response generation for all 6 agents |
| LLM (fallback) | Google Gemini 2.0 Flash | – | Used automatically if OpenAI calls fail twice |
| Embeddings | all-MiniLM-L6-v2 (sentence-transformers) | 3.x | Embeds the 80 KB articles and user questions |
| Vector database | FAISS | 1.8 | Semantic search over the knowledge base, filtered by category |
| External API | Alpha Vantage | – | Live stock and ETF quotes for the Market Analysis agent |
| External API | Tavily | – | Recent financial news with source URLs for the News Synthesizer |
| UI | Streamlit | 1.40 | Chat, Portfolio, Markets, Goals and Knowledge tabs |
| Charts | Plotly | 5.x | Allocation pie charts and goal projection charts |
| Deployment | Hugging Face Spaces | – | Hosts the live app with API keys stored as Space secrets |
| Testing | pytest + pytest-cov | 8.x | 64 unit and integration tests, 82% coverage |

---

## 5. Repository Structure

```
ai_finance_assistant/
├── app.py
├── src/
│   ├── agents/       # one file per agent
│   ├── core/         # config, LLM factory, logging
│   ├── data/         # KB articles, sample portfolios
│   ├── rag/          # ingest, chunk, retrieve
│   ├── web_app/      # Streamlit tabs and components
│   ├── utils/        # caching, formatting, disclaimers
│   └── workflow/     # LangGraph router and state
├── tests/
├── docs/
├── config.yaml
├── .env.example
├── requirements.txt
└── README.md
```

---

## 6. Setup Instructions

**Prerequisites:** Python 3.11+, an OpenAI API key, a free Alpha Vantage key and a free Tavily key.

```bash
git clone https://github.com/janedoe/finnie.git
cd finnie
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # add your keys
python -m src.rag.ingest      # builds the FAISS index from src/data/kb/
streamlit run app.py          # http://localhost:8501
pytest tests/ -v
```

| Variable | Required | Description |
|---|---|---|
| `OPENAI_API_KEY` | Yes | LLM for all agents |
| `ALPHA_VANTAGE_API_KEY` | Yes | Live market quotes |
| `TAVILY_API_KEY` | Yes | News search |
| `GOOGLE_API_KEY` | No | Gemini fallback LLM |
| `CACHE_TTL_MINUTES` | No | Market data cache duration (default 30) |

---

## 7. Usage Examples

**Concept question (Finance Q&A agent)**
> **User:** What's the difference between an ETF and a mutual fund?
> **Finnie:** Explains trading, fees and minimums in plain language, cites 2 KB articles and adds the education disclaimer.

**Portfolio (Portfolio Analysis agent)**
> **User:** *uploads sample_portfolio.csv*
> **Finnie:** Shows the allocation chart, flags that 62% is in one sector and explains what diversification means.

**Edge case: API limit reached**
> **User:** What's AAPL trading at?
> **Finnie:** Returns the cached quote with its timestamp and notes that live data refreshes later.

---

## 8. Deployment

- **Live URL:** https://huggingface.co/spaces/janedoe/finnie *(example)*
- **Platform:** Hugging Face Spaces (Streamlit SDK)
- **How to access:** Open the link; no login needed. Sample portfolios are in the Portfolio tab.
- **Steps:** see [docs/DEPLOYMENT.md](../DEPLOYMENT.md)

---

## 9. Testing & Evaluation

- 64 tests (unit and integration), 82% coverage.
- Covers router intent classification, each agent's tool calls, caching and API fallbacks, and disclaimer insertion.

---

## 10. Error Handling & Safeguards

- Alpha Vantage limit → 30-minute cache, then mock data labelled "sample data".
- LLM error → 2 retries with backoff, then Gemini fallback.
- Out-of-scope or advice-seeking questions → polite redirect plus disclaimer.
- Answers from the KB cite their source; if retrieval confidence is low, Finnie says so.

---

## 11. Troubleshooting

| Problem | Fix |
|---|---|
| "Rate limit" message on Markets tab | Free tier allows 25 calls/day. Wait or rely on the cache. |
| FAISS index not found | Run `python -m src.rag.ingest` first. |

---

## 12. Limitations & Future Work

- US markets only. Tax content covers US account types only.
- Next: voice input, Monte Carlo goal simulations, MCP server for Claude Desktop.

---

## 13. Acknowledgements

- Problem statement from the Applied Agentic AI program (ASU × Thunderbird School of Global Management).
- KB content summarised from Investor.gov, the Bogleheads wiki and Investopedia, with links in each article.
