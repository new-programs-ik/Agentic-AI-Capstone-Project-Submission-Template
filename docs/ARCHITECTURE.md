<!--
=====================================================================
 AGENT ARCHITECTURE DIAGRAM & DOCUMENTATION TEMPLATE  (Deliverable 04)
---------------------------------------------------------------------
 Required: a diagram AND an explanation of
   • agent roles
   • orchestration (how agents are coordinated)
   • workflows (how a request moves through the system)
 Diagrams can be Mermaid (renders on GitHub), draw.io, Excalidraw or
 an image. If you use an image, save it in docs/images/ and embed it.
 Replace every [PLACEHOLDER] and delete these comments before submitting.
=====================================================================
-->

# Architecture: [Project Name]

## 1. System Overview

[2–4 sentences describing the overall design: the orchestration pattern you chose,
how many agents there are, and the main external systems they use.]

### 1.1 Architecture Diagram

<!-- Show every agent, the orchestrator, tools/APIs, data stores, and the UI.
     Label arrows with what flows between components. -->

```mermaid
flowchart TB
    subgraph Client
        U[User] --> UI[Web UI: Streamlit / Gradio]
    end

    subgraph Orchestration
        UI -->|user message + session id| R{Router / Supervisor}
        R -->|intent = A| A1[Agent 1: name]
        R -->|intent = B| A2[Agent 2: name]
        R -->|intent = C| A3[Agent 3: name]
        R -->|out of scope| REJ[Polite refusal]
    end

    subgraph Tools_and_Data[Tools & Data]
        A1 -->|query| VDB[(Vector DB)]
        A2 -->|API call| EXT[External API]
        A3 -->|SQL / CRUD| DB[(Database)]
    end

    A1 & A2 & A3 -->|result + sources| AGG[Response Composer]
    AGG --> UI
    MEM[(Session state / memory)] -.-> R
```

<!-- If you used an exported image instead:
![Architecture diagram](images/architecture.png) -->

---

## 2. Agent Roles

<!-- One row per agent, including the orchestrator/router. -->

| Agent | Responsibility | Inputs | Outputs | Tools / APIs used |
|---|---|---|---|---|
| [Router / Supervisor] | [Classifies intent and dispatches to the right agent] | [User message, state] | [Next agent to call] | [LLM] |
| [Agent 1] | [What it does] | [ ] | [ ] | [e.g., Vector DB retriever] |
| [Agent 2] | [ ] | [ ] | [ ] | [e.g., Alpha Vantage API] |
| [Agent 3] | [ ] | [ ] | [ ] | [ ] |

For each agent, add a short subsection:

### 2.1 [Agent 1 name]

- **Purpose:** [ ]
- **Prompt strategy:** [Key system-prompt rules, e.g., "answer only from retrieved context"]
- **Tools:** [Function names and what they do]
- **Failure behaviour:** [What happens if its tool or LLM call fails]

### 2.2 [Agent 2 name]

- **Purpose:** [ ]
- **Prompt strategy:** [ ]
- **Tools:** [ ]
- **Failure behaviour:** [ ]

---

## 3. Orchestration

### 3.1 Pattern

<!-- Pick the one(s) you used and explain why. -->

- [ ] **Router**: one LLM call classifies intent, then a single specialist runs
- [ ] **Supervisor**: a supervisor agent calls specialists, possibly several in sequence
- [ ] **Sequential pipeline / state machine**: fixed stages with conditional edges
- [ ] **Distributed (A2A)**: agents run as separate services and talk over a protocol
- [ ] **Other:** [ ]

**Why this pattern:** [Trade-offs you considered.]

### 3.2 Routing Logic

[How the next step is chosen: LLM classification, structured output, rules, thresholds.]

| Condition | Routed to |
|---|---|
| [e.g., intent == "portfolio"] | [Portfolio Analysis Agent] |
| [e.g., retrieval score < 0.6] | [Escalation / ticket creation] |
| [e.g., critic verdict == NEEDS_REVISION] | [Copywriter (max 2 loops)] |

### 3.3 Shared State

<!-- The state object passed between nodes/agents. -->

```python
class AgentState(TypedDict):
    messages: list            # conversation history
    session_id: str
    intent: str | None        # set by router
    [field]: [type]           # [purpose]
```

### 3.4 Memory

- **Short-term (within a session):** [e.g., LangGraph checkpointer keyed by thread_id]
- **Long-term (across sessions):** [e.g., user preferences in SQLite] / Not implemented

---

## 4. Workflows

<!-- Document at least 2–3 key user flows end to end, including one
     error or edge-case flow. Sequence diagrams work well here. -->

### 4.1 Workflow: [Main happy path, e.g., "Ask a finance question"]

```mermaid
sequenceDiagram
    actor User
    participant UI
    participant Router
    participant Agent as Specialist Agent
    participant KB as Vector DB / API
    User->>UI: Question
    UI->>Router: message + session id
    Router->>Router: classify intent
    Router->>Agent: dispatch
    Agent->>KB: retrieve / call tool
    KB-->>Agent: context / data
    Agent-->>Router: answer + sources
    Router-->>UI: final response
    UI-->>User: answer with citations
```

**Steps:**
1. [ ]
2. [ ]
3. [ ]

### 4.2 Workflow: [Second flow, e.g., "Multi-agent / multi-step request"]

[Diagram + steps]

### 4.3 Workflow: [Error or edge case, e.g., "External API is down"]

[Diagram + steps showing the fallback]

---

## 5. Data & Retrieval (if applicable)

- **Data sources:** [ ]
- **Ingestion:** [Loading, cleaning]
- **Chunking:** [Strategy, size, overlap, and why]
- **Embeddings / index:** [Model, vector store]
- **Retrieval:** [Top-k, filters, hybrid search, re-ranking, score threshold]

---

## 6. Guardrails, Security & Error Handling

| Risk | Safeguard |
|---|---|
| Hallucination | [e.g., grounding rules, cite sources, "I don't know" fallback] |
| Prompt injection | [ ] |
| PII / sensitive data | [ ] |
| API failure / rate limits | [e.g., retries, caching, mock fallback] |
| Secrets | [Environment variables / Secret Manager; never committed] |

---

## 7. Key Design Decisions & Trade-offs

| Decision | Options considered | Choice & reason |
|---|---|---|
| [e.g., Orchestration framework] | [LangGraph, CrewAI] | [ ] |
| [e.g., Vector DB] | [FAISS, Chroma] | [ ] |
| [ ] | [ ] | [ ] |
