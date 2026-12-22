<!--
=====================================================================
 DEPLOYMENT GUIDE TEMPLATE  (supports Deliverable 02)
 Deliverable 02 = a working application that evaluators can access.
 Fill in the "Our deployment" section; the rest is guidance you can delete.
=====================================================================
-->

# Deployment: [Project Name]

## Our Deployment

| Item | Details |
|---|---|
| **Live URL** | [https://your-deployed-app-url] |
| **Platform** | [e.g., Hugging Face Spaces] |
| **Entry point** | [e.g., `app.py`] |
| **Python version** | [e.g., 3.12] |
| **Secrets configured** | [e.g., `OPENAI_API_KEY`, `TAVILY_API_KEY` set as platform secrets] |
| **Test inputs for evaluators** | [e.g., sample portfolio CSV in `data/samples/`, customer ID 5] |
| **Last verified working** | [Date] |

### Steps we followed

1. [ ]
2. [ ]
3. [ ]

### How to redeploy

```bash
[commands]
```

---

## Guidance: Choosing a Platform (delete before submitting)

| Platform | Good for | Notes |
|---|---|---|
| **Hugging Face Spaces** | Gradio or Streamlit apps (Projects 1, 3, 4, 5) | Free CPU tier. Add API keys under *Settings → Variables and secrets*. For Gradio, launch with `server_name="0.0.0.0"`. |
| **Streamlit Community Cloud** | Streamlit apps (Projects 1, 2, 5) | Connects to your GitHub repo. Add keys under *App settings → Secrets*. |
| **Google Cloud Run / Vertex AI Agent Engine** | Containerised or distributed agents (required for Project 6) | Specialists on Cloud Run, orchestrator on Agent Engine. Store secrets in Secret Manager. |
| **Render / Railway** | Any Dockerised web app | Free tiers may sleep when idle, so the first load can be slow. |
| **LangGraph Platform** | LangGraph graphs (Project 2 option) | Pair with a UI so evaluators can interact. |

### Project-specific tips

- **Project 1 (Finnie):** Alpha Vantage allows 25 requests/day. Cache results and include mock data so the live demo never breaks.
- **Project 3 (Call Center):** Use `WHISPER_MODEL_SIZE=tiny` or `base` on free CPU hosting. Large models take 25+ minutes per call on CPU.
- **Project 4 (Music Store):** Pin Python 3.12. Python 3.13 breaks Gradio.
- **Project 5 (SmartDesk):** If the live ticketing API isn't available, document the mocked mode clearly so evaluators know what to expect.
- **Project 6 (Creative Studio):** Include your deploy and teardown scripts, and share the orchestrator endpoint or UI that evaluators should use.

---

## Pre-submission Checks

- [ ] The live URL opens in a private/incognito browser window, with no login to your personal accounts needed.
- [ ] Every main flow works on the deployed version, not just locally.
- [ ] API keys are stored as platform secrets, not in code or committed files.
- [ ] Usage limits or budget alerts are set on your API keys.
- [ ] The app stays up until grading is complete. Don't delete or pause it after submitting.
- [ ] The live URL appears at the top of your README.
