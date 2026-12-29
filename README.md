# Applied Agentic AI (Pro-Code) Capstone Project Submission Template

**Applied Agentic AI · Arizona State University (ASU) × Thunderbird School of Global Management**

This repository is the starting point for your capstone submission in the **Pro-Code program**. It gives your project the structure evaluators expect and covers all **5 required deliverables**. Fill it in with your own project, then submit your repository link.

> In the **No-Code** or **Low-Code** program? Use the [No-Code & Low-Code submission template](https://github.com/new-programs-ik/agentic-ai-capstone-submission-template-low-code-no-code) instead.

---

## The 5 Required Deliverables

| # | Deliverable | What evaluators look for | Where it goes in this template |
|---|---|---|---|
| 01 | **GitHub repository** | Complete source code for the capstone project | This whole repository: your code goes in `src/` |
| 02 | **Working application deployment** | A working application that evaluators can access | Live URL at the top of your README, details in [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) |
| 03 | **README** | Project overview, problem statement and setup instructions | [`README_TEMPLATE.md`](README_TEMPLATE.md), which becomes your `README.md` |
| 04 | **Agent architecture diagram & documentation** | Diagram and explanation of agent roles, orchestration and workflows | [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) |
| 05 | **Technology stack table** | Frameworks, LLMs, APIs, databases and the purpose of each | Section 4 of [`README_TEMPLATE.md`](README_TEMPLATE.md) |

### Eligibility

| ✅ Eligible | ❌ Not eligible |
|---|---|
| All 5 deliverables submitted **and** the capstone successfully completed by the cohort deadline or within the **14-day grace period**. | Any deliverable missing, the capstone not successfully completed, **or** submitted more than **14 calendar days** after the cohort deadline. |

---

## Getting Started

1. **Create your repository.** Click **Use this template → Create a new repository** at the top of this page. Alternatively, click **Code → Download ZIP**, create a new repository in your own GitHub account, and add the unzipped files to it.
2. **Add your code.** Move your project code into `src/`. Rename or add folders to match your project. If your problem statement prescribes a structure (Projects 3, 4 and 6 do), follow that instead.
3. **Write your README.** Replace this file with the template, then fill in every `[placeholder]`:
   ```bash
   mv README_TEMPLATE.md README.md
   ```
4. **Document your architecture.** Fill in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): diagram, agent roles, orchestration and workflows.
5. **Deploy your app.** Follow [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) and add the live URL to the top of your README.
6. **Set up secrets safely.** Copy `.env.example` to `.env` for local use. **Never commit `.env` or any API key.**
7. **Check everything.** Go through [`SUBMISSION_CHECKLIST.md`](SUBMISSION_CHECKLIST.md) and tick every item.
8. **Clean up.** Delete the guidance comments and the `docs/examples/` folder, then submit your repository link.

> 💡 Not sure what a finished README looks like? See the filled-in example: [`docs/examples/SAMPLE_README_Finnie.md`](docs/examples/SAMPLE_README_Finnie.md).

---

## What's in This Template

```
.
├── README.md                     # This guide. Replace it with README_TEMPLATE.md
├── README_TEMPLATE.md            # Deliverables 03 + 05: your project README
├── SUBMISSION_CHECKLIST.md       # Tick every item before submitting
├── app.py                        # Entry point: start your application here
├── src/
│   ├── agents/                   # One module per agent
│   ├── workflow/                 # Orchestration graph, routing, state
│   ├── tools/                    # API clients and tool functions
│   ├── rag/                      # Ingestion, chunking, retrieval
│   ├── ui/                       # Web interface
│   └── core/                     # Config, logging, LLM factory
├── data/                         # Knowledge base and sample data (no secrets)
├── tests/
│   ├── unit/
│   └── integration/
├── docs/
│   ├── ARCHITECTURE.md           # Deliverable 04
│   ├── DEPLOYMENT.md             # Deliverable 02
│   ├── images/                   # Diagrams and screenshots
│   └── examples/
│       └── SAMPLE_README_Finnie.md
├── .env.example                  # Every environment variable, placeholder values only
├── .gitignore                    # Keeps .env, keys and local data out of git
├── requirements.txt
└── Dockerfile                    # Optional unless your project requires it
```

---

## Project-Specific Requirements

Each capstone also has its own functional requirements. Re-read your problem statement and grading rubric. [`SUBMISSION_CHECKLIST.md`](SUBMISSION_CHECKLIST.md) lists the core items for each project:

1. Finnie: AI Finance Assistant
2. ContentBlitz: Content Marketing Agent
3. Call Center Intelligence System
4. Multi-Agent Customer Support
5. SmartDesk AI: IT & HR Help Desk
6. Multi-Agent Creative Studio

---

## Need Help?

Bring your questions to instructor-led office hours. The program team will share the schedule.
