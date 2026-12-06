# Dream11 Genie 🏏

The Week 1 project for **Agentic AI for Developers**. A ReAct **agent** (LLM + tools + loop)
that answers cricket questions and can build a fantasy XI — a captain, a vice-captain,
and a one-line reason for every pick.

Built with **LangGraph** + **Groq** (free tier). Data is baked-in sample data
(`data.py`) so it runs offline and deterministically; the tools are structured so a real
sports API can drop in later without touching the agent.

## What it demonstrates (Week 1 skills)
- The agent loop and the **ReAct** pattern (reason → act → observe)
- **Native tool calling** — four tools the model decides when to use
- **Structured output** — a validated `Team` the UI can render
- **LangChain** `create_agent` as the spine (it runs on LangGraph underneath)

## Setup

```bash
# 1. from this folder, create a virtual env
python3 -m venv .venv && source .venv/bin/activate

# 2. install
pip install -r requirements.txt

# 3. add your FREE Groq key
cp .env.example .env
#   then edit .env and paste your key from https://console.groq.com/keys
```

## Run

```bash
# offline sanity check (no key needed) — tests tools + schema
python test_offline.py

# the agent (needs the Groq key)
python run.py                 # defaults to "CSK vs MI"
python run.py "CSK vs MI"     # a fixture with sample data
python run.py "CSK vs MI" -q  # hide the reasoning trace

# the web UI
streamlit run app.py
```

In the UI, choose a fixture and enter a cricket question (for example, "Who is the
best batsman to pick among these squads?"). Choose **Ask Genie** for a written answer,
or **Generate my XI** to build a team using your optional preferences. Answers are
based on the project's illustrative sample data, not live match data.

## Files
| File | Role |
|------|------|
| `data.py` | Baked-in sample squads, form notes & pitch report |
| `tools.py` | The four agent tools (the "hands") |
| `validate.py` | The hard rules in code — 11 players, role quotas, ≤100 credits, ≤7 per team, plus deterministic credit repair |
| `schema.py` | The `Team` / `Pick` structured-output schema |
| `agent.py` | The LangGraph ReAct agent, `pick_team()` and `answer_question()` |
| `run.py` | CLI runner (prints the XI + a trace) |
| `app.py` | Streamlit UI |
| `test_offline.py` | Offline tests for questions, tools, schema and validation |

## Going live
Replace the bodies in `tools.py` with real API calls (keep the signatures). The agent,
schema and UI don't change.


py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m streamlit run app.py
or
& ".\.venv\Scripts\python.exe" -m streamlit run app.py

-------------------------------------------------------------------------------------------

run.py or app.py
       |
       v
agent.pick_team()
       |
       v
LangGraph ReAct agent
       |
       v
tools.py -> data.py
       |
       v
LLM generates a recommendation
       |
       v
schema.Team structured output
       |
       v
validate.validate_team()
       |
       +-- Invalid --> structured correction attempts
       |
       +-- Still invalid --> validate.repair_credits()
       |
       v
Final valid Team
       |
       v
CLI formatting or Streamlit UI

The clearest concept-to-implementation understanding is:

data.py → tools.py → schema.py → validate.py → agent.py → run.py/app.py