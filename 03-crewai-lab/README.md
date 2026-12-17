# Placement Desk · CrewAI ke 6 practical labs

Ek fictional internship ke questions pe kaam karo. Pehle source dhoondo, phir decide karo ki ek aur search chahiye ya nahi. Draft ke citations check karo. Human approve kare tabhi `final` field fill hogi. Koi email ya application send nahi hoti.

**Pehli baar** Windows par Python 3.12 (64-bit) aur internet chahiye. ZIP extract karo, short path rakho jaise `D:\CrewAI-Lab`. Folder mein **start_windows.bat** double-click karo. Packages install hone ke baad terminal mein “Application startup complete” aayega. Browser mein [Placement Desk](http://127.0.0.1:8000) kholo. Stop karne ke liye terminal mein Ctrl+C.

**Offline practice** default hai. CrewAI Flow, Crew, Agent, Task, Knowledge aur guardrail code execute hota hai. LLM ki jagah scripted Python responses milte hain. Koi API key nahi chahiye. Live model ke liye neeche Groq setup hai.

![Browser mein pending draft aur uske dono retrieval steps](docs/preview.png)

## First 5 minutes

1. Default question `Stipend aur location kya hai?` ke saath **Run flow** dabao. Trace mein retrieval do baar dikhega. Pehli search mein sirf ek source milta hai.
2. `knowledge/role.txt` ki lines 1 aur 2 se numbers aur location verify karo. **Approve** dabao. Final answer aayega.
3. `Eligibility?` par **Run flow** dabao. ID copy karo, page reload karo, **Resume a run** mein ID load karo. Reason likhkar **Reject** karo. Draft review history mein rahega, final empty rahega.
4. `Dress code?` try karo. Data missing hone par `needs_info` aana chahiye. Ab [Hinglish walkthrough](docs/LEARN.md) ka exercise 2 try karo.

## Manual setup (Windows PowerShell)

Agar batch file already use kar li, installation steps skip kar sakte ho. Project root woh folder hai jisme README.md hai.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt -c windows-py312.txt
.\.venv\Scripts\python.exe -m uvicorn app.api:app --host 127.0.0.1 --port 8000
```

### Git Bash on Windows

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements-dev.txt -c windows-py312.txt
python -m uvicorn app.api:app --host 127.0.0.1 --port 8000
```

### Linux or macOS

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m uvicorn app.api:app --host 127.0.0.1 --port 8000
```

## Code kis order mein padhein

Naya terminal project root mein kholo. Git Bash mein `source .venv/Scripts/activate` chalao. PowerShell mein activation ki jagah har `python` ko `.\.venv\Scripts\python.exe` se replace kar sakte ho.

| Lab | Run from root | Main code | Experiment |
|---|---|---|---|
| 01 · Flow and state | `python -m lessons.l01_state` | `app/flow.py`, `app/models.py` | Same ID se 2 visits, new ID se 1 |
| 02 · Knowledge and Agentic RAG | `python -m lessons.l02_rag` | `app/knowledge.py`, `app/agents.py` | Top-1 result ko second search se compare karo |
| 03 · Guardrails | `python -m lessons.l03_guards` | `app/guards.py` | Invented ID block hote dekho |
| 04 · Human review | `python -m lessons.l04_review` | `app/store.py`, `app/demo.py` | Enter se pending rakho, ID se resume karo |
| 05 · Tests and traces | `python -m lessons.l05_evaluate` | `tests/`, `app/flow.py` | Expected IDs aur timings compare karo |
| 06 · API and Docker | `python -m lessons.l06_api` | `app/api.py`, `Dockerfile`, `compose.yaml` | Pehle local server ya Compose start karo |

### Test suite

```bash
python -m pytest -q
python -m pytest -q -k guardrail_retry
```

Tests offline hain. Groq HTTP response bhi simulate kiya gaya hai. CrewAI internal deprecation warnings dikha sakta hai. Last line mein passed/failed dekho. Real model ka accuracy score in tests se nahi milta.

## Optional live Groq mode

Project root mein `.env.example` ki copy `.env` naam se banao. Windows par file extensions visible rakho. `.env.txt` kaam nahi karega.

```dotenv
LAB_MODE=groq
GROQ_API_KEY=replace_with_your_own_key
GROQ_MODEL=llama-3.3-70b-versatile
```

[Groq console](https://console.groq.com/keys) mein apni key banao. Provider ki [model list](https://console.groq.com/docs/models) mein available JSON-mode compatible model choose karo. Server restart karo. Header mein **Groq · live** aana chahiye. Credentials verify tab honge jab tum actual question run karoge. Planner aur editor ki alag requests hoti hain. Provider rate limits aur charges apply ho sakte hain. Groq ko question, topic index aur selected text jaata hai. Practice mein fictional data hi rakho. Key browser mein paste ya GitHub par commit mat karna.

`LAB_MODE=offline` karke restart karne se practice mode wapas aayega. Lessons 02, 05 aur pytest reproducible results ke liye hamesha offline chalte hain.

## Docker Desktop

Local Python server pehle stop karo. Docker Desktop Linux containers mode mein chalao. Terminal mein ye commands project root se run karo.

```bash
docker compose config --quiet
docker compose up --build
```

[App](http://127.0.0.1:8000) · [Health](http://127.0.0.1:8000/health) · [Swagger UI](http://127.0.0.1:8000/docs) · [Status counts](http://127.0.0.1:8000/metrics)

Dusre terminal mein `docker compose ps` aur `docker compose logs --tail 30 desk` try karo. Stop with `docker compose down`. Named volume pending reviews ko preserve karta hai. Local Python aur Docker ke databases alag hain. Changed knowledge ko container mein laane ke liye rebuild karo. `.env` image mein copy nahi hoti. Compose specific values runtime par pass karta hai.

[API examples, deployment checks and troubleshooting](docs/API.md) · [Concepts, experiments and interview answers](docs/LEARN.md)

**Scope.** Single-user local teaching app. Keyword search, small text chunks aur exact excerpts use hote hain. Open-ended semantic search, multi-user access control, HTTPS aur public hosting is demo ka part nahi hain. Fictional Orbit Lab data ko real vacancy mat samajhna.
