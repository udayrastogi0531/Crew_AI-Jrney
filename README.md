# CrewAI Journey

**From one email assistant to a placement desk that checks its sources, waits for approval and records request outcomes.**

Explore **4 notebooks**, **2 Python lessons**, a **4-agent marketing project**, a **21-page masterclass** and **12 practical labs**. Choose a topic, predict its output and compare your answer with the code.

[Start here](#start-here) · [Quick revision](#quick-revision) · [Setup](#run-locally) · [Lessons](#crash-course) · [Notes](#masterclass) · [Labs 01–06](#placement-desk) · [Labs 07–12](#advanced-labs) · [Interview practice](#interview-practice) · [Tests](#tests-and-troubleshooting) · [Fixes](#troubleshooting)

## Start here

[01 · Crash course](01-crash-course/) · [02 · Masterclass](02-masterclass/) · [03 · Placement Desk](03-crewai-lab/) · [04 · Advanced](04-crewai-advanced/)

| I want to… | Open this first | What to do |
| --- | --- | --- |
| Understand agents without installing anything | [01 · Email assistant](01-crash-course/1_email_agent.ipynb) | Find `role`, `goal` and `expected_output`. Compare the input email with the saved result. |
| Revise the theory | [02 · Masterclass page guide](02-masterclass/README.md) | Read PDF page 19, then trace the [researcher and writer](01-crash-course/3_crew.ipynb). |
| Try a working app without an API key | [03 · Placement Desk](03-crewai-lab/README.md) | [Start the app](#run-locally), ask about stipend and location, then check both citations before approving. |
| Explore MCP, memory or vector search | [04 · Advanced labs](04-crewai-advanced/README.md) | Pick a [lab by topic](#advanced-labs). No setup from 03 is required. |
| Prepare for an interview | [Worked example](#follow-one-question) · [Self-test](#interview-practice) | Predict the next step before reading each answer. |

**First time here?** Read lessons 1–3, try the Placement Desk demo, then follow labs 01–10, 12 and 11. Lab 11 comes last because it monitors the pipeline you build in Lab 12.

**Only 10 minutes?** Spend 2 minutes on [key terms](#quick-revision), 4 on [one question through the system](#follow-one-question), and 4 explaining [why the two search methods behave differently](#keyword-vs-vector-search).

## Quick revision

**Looking for a specific example?** [Marketing crew](#marketing-project) · [Flow and guardrails](#labs-01-to-06) · [MCP and memory](#advanced-labs) · [RAG comparison](#keyword-vs-vector-search) · [Monitoring](#monitor-a-request)

| Concept | Hinglish memory cue | Where it shows up |
| --- | --- | --- |
| Agent | Kaun karega aur uska goal kya hai? | [Email assistant](01-crash-course/1_email_agent.ipynb) improves clarity and tone. |
| Task | Kya deliver karna hai? Output kaisa dikhega? | [Task prompts](01-crash-course/config/tasks.yaml) describe the facts and the blog summary. |
| Tool | Agent kaunsa function use kar sakta hai? | [Custom tool](01-crash-course/2_email_agent_with_tool.ipynb) suggests simpler words for jargon. |
| Crew | Kaun se agents aur tasks ek saath kaam karenge? | [Blog crew](01-crash-course/5_yaml.py) pairs a researcher with a writer. |
| Context | Is task ko pichhle task ka kaunsa result chahiye? | [Lesson 3](01-crash-course/3_crew.ipynb) passes the research to the writer with `context=[task1]`. |
| Flow | Ab kis step par jaana hai? | [PlacementFlow](03-crewai-lab/app/flow.py) routes to a draft or asks for more information. |
| State | Is run mein ab tak kya hua? | [Run](03-crewai-lab/app/models.py) holds the question, evidence, events, draft and review status. |
| Knowledge | Verified fact kahan se milega? | [Handbook](03-crewai-lab/knowledge/role.txt) stores the internship terms. |
| Memory | Pichhli interaction se kya yaad rakhna hai? | [Lab 08](04-crewai-advanced/labs/l08_memory.py) recalls a student's study preference. |
| Guardrail | Result use karne se pehle kya check karna hai? | [Citation check](03-crewai-lab/app/guards.py) rejects repeated or unseen IDs. |
| Human review | Final decision kaun lega? | [Review store](03-crewai-lab/app/store.py) lets a person accept or reject a pending draft once. |

**Remember the distinction.** “The stipend is ₹20,000” belongs in **knowledge**. “I prefer explanations in Hinglish” belongs in **memory**. “We found the stipend and still need the location” belongs in **state**. Passing those findings to the writer gives it **context**.

## Run locally

Reading the notebooks, sample drafts and notes on GitHub requires no setup. For the two Placement Desk projects, use **Python 3.12 x64** and a separate virtual environment per folder. The first install needs internet access. Both projects default to scripted model responses, so you can practise without a provider key.

```bash
git clone https://github.com/udayrastogi0531/Crew_AI-Jrney.git
cd Crew_AI-Jrney
```

Already have a clone? Open the directory containing `01-crash-course` through `04-crewai-advanced`. Start each setup below in a **fresh terminal at that directory**.

### Windows quick start

| Project | Double-click in File Explorer | First action |
| --- | --- | --- |
| Placement Desk | [03-crewai-lab/start_windows.bat](03-crewai-lab/start_windows.bat) | Wait for `Application startup complete`. Open [the desk](http://127.0.0.1:8000) and click **Run flow**. |
| Advanced | [04-crewai-advanced/start_windows.bat](04-crewai-advanced/start_windows.bat) | Enter `7` for the tool demo, `12` for retrieval, `T` for tests or `Q` to quit. |

<details>
<summary><strong>Windows Git Bash · copy the commands for your chosen folder</strong></summary>

**03 · Placement Desk**

```bash
cd 03-crewai-lab
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements-dev.txt -c windows-py312.txt
python -m lessons.l02_rag
python -m uvicorn app.api:app --host 127.0.0.1 --port 8000
```

Open [Placement Desk](http://127.0.0.1:8000) or [API docs](http://127.0.0.1:8000/docs). Stop the server with **Ctrl+C**.

**04 · Advanced** — in a fresh terminal at the repository root.

```bash
cd 04-crewai-advanced
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements-dev.txt -c windows.txt
python run.py
```

Next time, enter the relevant folder and run `source .venv/Scripts/activate` before using the lab commands. In PowerShell, use `.\.venv\Scripts\python.exe` in place of `python` after creating the environment.

</details>

<details>
<summary><strong>Linux and macOS · local Python setup</strong></summary>

**03 · Placement Desk**

```bash
cd 03-crewai-lab
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m lessons.l02_rag
python -m uvicorn app.api:app --host 127.0.0.1 --port 8000
```

**04 · Advanced** — start again at the repository root. The command below selects the supplied constraints for Linux x64.

```bash
cd 04-crewai-advanced
python3.12 -m venv .venv
source .venv/bin/activate
if [ "$(uname -sm)" = "Linux x86_64" ]; then
  python -m pip install -r requirements-dev.txt -c linux.txt
else
  python -m pip install -r requirements-dev.txt
fi
python run.py
```

</details>

<details>
<summary><strong>Optional live mode · Groq for decisions or Ollama for embeddings</strong></summary>

Each project reads its own local `.env`. The two lab folders have no `.env.example` in this checkout. Create `.env` manually in the folder you are running. Keep it out of Git. The default offline exercises need no file.

- **03** — set `LAB_MODE=groq`, `GROQ_API_KEY` and `GROQ_MODEL` in `03-crewai-lab/.env`. Choose an available model with JSON support. Restart the server. Set `LAB_MODE=offline` and restart to switch back.
- **04** — set `GROQ_API_KEY` and `GROQ_MODEL` in `04-crewai-advanced/.env`. Run `python -m labs.l12_rag "Compare Orbit and Pine pay" --groq`. The Lab 11 HTTP server always uses the offline planner.
- **Local embeddings** — with Ollama running, use `ollama pull nomic-embed-text`, then `python -m labs.l12_rag "Pine skills" --ollama` from 04. This changes the encoder. The planner stays scripted unless you also pass `--groq`.

Live calls can send questions and evidence to the provider and consume quota. Use the fictional examples. See [03 mode settings](03-crewai-lab/README.md) and [04 model options](04-crewai-advanced/README.md).

</details>

[↑ Start here](#start-here)

## Crash course

Read the [original course notes](01-crash-course/README.md) alongside the examples. Each row adds one idea to the previous exercise.

| Lesson | Read the code | Check your understanding |
| --- | --- | --- |
| 1 · First agent | [Professional email](01-crash-course/1_email_agent.ipynb) | The agent has an ongoing goal. Which task defines the deliverable for this particular email? |
| 2 · Tool use | [Jargon helper](01-crash-course/2_email_agent_with_tool.ipynb) | Find `_run` and `tools=[jt]`. What does the Python function do, and what remains for the agent? |
| 3 · Handoff | [Research → blog](01-crash-course/3_crew.ipynb) | Follow `{topic}` from `kickoff` to the researcher. Which facts are passed to the writer? |
| 4 · Search | [Research with Serper](01-crash-course/4_crew_with_tools.ipynb) | Compare the two agents' tools. Only the researcher gets search access. |
| 5 · Configuration | [BlogCrew](01-crash-course/5_yaml.py) | Match the keys in [agents.yaml](01-crash-course/config/agents.yaml) and [tasks.yaml](01-crash-course/config/tasks.yaml) to the Python methods. |
| 6 · Memory | [Two kickoffs](01-crash-course/6_memory.py) | The second question says “this sector.” What information from the first run would make that meaningful? |

**Read the handoff in plain English.** The research task requests 3–5 facts. The writing task asks for a 100-word summary. The writer receives the first result through `context=[task1]`. Adding a search tool changes how the researcher gathers facts. It leaves the writer's assignment intact.

<details>
<summary><strong>Running the original course examples</strong></summary>

The course selects [Python 3.10](01-crash-course/.python-version) and has its own [project dependencies](01-crash-course/pyproject.toml) and [uv lockfile](01-crash-course/uv.lock). Keep these separate from the Python 3.12 labs. From the repository root, with `uv` installed, use Git Bash or a Unix shell.

```bash
cd 01-crash-course
uv sync --frozen
cp -n .sample_env .env
```

Fill the local file using the [blank key template](01-crash-course/.sample_env). The examples reference Gemini and the search examples also use Serper. Check access to the exact model and embedding IDs in the lesson before spending quota. Run `uv run --frozen python 5_yaml.py` for the blog example. For notebooks, select the course environment in your notebook editor.

</details>

### Marketing project

The [marketing crew](01-crash-course/marketing-crew/crew.py) takes an Excel automation product, an SME audience and a ₹50,000 budget. Read the [four roles](01-crash-course/marketing-crew/config/agents.yaml) beside the [eight task prompts](01-crash-course/marketing-crew/config/tasks.yaml).

| Stage | Follow the saved work | Revision question |
| --- | --- | --- |
| Research and positioning | [Market report](01-crash-course/marketing-crew/resources/saved_drafts/market_research_report.md) → [Strategy](01-crash-course/marketing-crew/resources/saved_drafts/marketing_strategy.md) | Which customer problem drives the campaign? |
| Scheduling | [Content calendar](01-crash-course/marketing-crew/resources/saved_drafts/content_calendar.md) | How does one theme become several deliverables? |
| Production and review | [Posts](01-crash-course/marketing-crew/resources/saved_drafts/posts/) · [Reel script](01-crash-course/marketing-crew/resources/saved_drafts/reels/reel_script_time_savings.md) | Which fields in the `Content` schema could a reviewer check automatically? |

**Before a live run** — the original script defines `content_creator_social_media` but calls `content_writer_social_media` in three tasks. Align those names in a working copy before running the full crew. Existing examples are under `resources/saved_drafts/`. New outputs target `resources/drafts/`.

## Masterclass

[Open the 21-page PDF](02-masterclass/resources/CrewAI%20MasterClass.pdf) · [Downloadable HTML guide](02-masterclass/resources/crewai_masterclass.html) · [Full page map](02-masterclass/README.md)

GitHub shows the HTML source. Download the file and open it in a browser for the formatted guide.

| PDF starting pages | HTML sections | Pair the theory with practice |
| --- | --- | --- |
| 2, 5, 10 · Introduction, components and characteristics | 1–6 | Explain why a single [email agent](01-crash-course/1_email_agent.ipynb) can handle the first task. |
| 13, 16 · Philosophy and crew components | 7–10 | Draw the dependency between the [researcher and writer](01-crash-course/3_crew.ipynb). |
| 18, 19 · Setup and first crew | 11–13 | Compare [search tools](01-crash-course/4_crew_with_tools.ipynb) with [output checks](03-crewai-lab/app/guards.py). |
| 20 · Project | 14–17 | Trace [memory](01-crash-course/6_memory.py) and [flow routing](03-crewai-lab/app/flow.py) in separate examples. |

[↑ Start here](#start-here)

## Placement Desk

**Labs 01–06** · [App guide](03-crewai-lab/README.md) · [Hinglish exercises](03-crewai-lab/docs/LEARN.md) · [API examples](03-crewai-lab/docs/API.md) · [Screenshot](03-crewai-lab/docs/preview.png)

The desk answers questions about a fictional internship. It saves a cited draft for review. Approving a draft only fills the `final` field locally. It never sends an email or application.

### Follow one question

Ask **“Stipend aur location kya hai?”** in offline mode. Before clicking **Run flow**, open the two facts in [role.txt](03-crewai-lab/knowledge/role.txt). The answer should mention **₹20,000 per month** and **hybrid work in Bhopal with two office days per week**.

```mermaid
flowchart TD
    A["Ask a question"] --> B["Retrieve one fact"]
    B --> C{"Enough evidence?"}
    C -->|"Missing topic"| D["Search once more"]
    D --> E{"Ready to answer?"}
    C -->|"Yes"| F["Check citations"]
    C -->|"Abstain"| G["needs_info"]
    E -->|"No"| G
    E -->|"Yes"| F
    F -->|"Valid IDs"| H["Save pending draft"]
    H --> I{"Human review"}
    I -->|"Approve"| J["Copy draft to final"]
    I -->|"Reject with reason"| K["Keep final empty"]
```

| Trace step | Expected observation | Why it happens |
| --- | --- | --- |
| 1 · Retrieve | `location` arrives first | [LocalIndex.search](03-crewai-lab/app/knowledge.py) gives each relevant row one match out of five unique query words. With equal scores, IDs sort alphabetically. The first request takes one hit. |
| 2 · Plan | `search` for `stipend` | [practice_plan](03-crewai-lab/app/agents.py) compares the requested topics with evidence already present. |
| 3 · Retrieve again | `location` and `stipend` are now present | [PlacementFlow](03-crewai-lab/app/flow.py) allows one extra search, takes up to two results and skips repeated IDs. |
| 4 · Draft | `pending` with source IDs and file lines | The editor selects IDs. [render](03-crewai-lab/app/guards.py) copies their original text. The draft can now be checked against the handbook. |
| 5 · Review | `approved` fills `final` | [Store.review](03-crewai-lab/app/store.py) updates only a pending row. A rejection requires a reason and leaves `final` empty. |

**Try the other path.** Ask `Dress code?`. The handbook has no matching fact, so expect `needs_info`. Ask [`Eligibility?`](03-crewai-lab/knowledge/drive.txt), save the run ID, reload the page and resume it. Reject the draft with a reason. How is that different from missing evidence?

### Labs 01 to 06

Run these commands inside `03-crewai-lab` with its environment active. Select the lab title to open the exact exercise.

| Lab | Command | What to check |
| --- | --- | --- |
| [01 · Flow and state](03-crewai-lab/lessons/l01_state.py) | `python -m lessons.l01_state` | Two kickoffs with the same ID produce `Saved visits = 2`. Follow `@start` → `@router` → `@listen`. |
| [02 · Agentic RAG](03-crewai-lab/lessons/l02_rag.py) | `python -m lessons.l02_rag` | Compare `One search` with `After planner`. Identify which query recovered the missing fact. |
| [03 · Guardrails](03-crewai-lab/lessons/l03_guards.py) | `python -m lessons.l03_guards` | An empty list fails the schema. `salary_999` passes the shape check and fails the evidence check. `stipend` passes both. |
| [04 · Human review](03-crewai-lab/lessons/l04_review.py) | `python -m lessons.l04_review` | Press Enter to leave a draft pending. Use `python -m app.demo --resume RUN_ID` with the printed ID. |
| [05 · Evaluation](03-crewai-lab/lessons/l05_evaluate.py) | `python -m lessons.l05_evaluate` | Eight scripted cases check both the evidence set and status. Inspect the first mismatch before looking at timings. |
| [06 · HTTP API](03-crewai-lab/lessons/l06_api.py) | `python -m lessons.l06_api` | Keep the server on port 8000 running in another terminal. Inspect the saved ID and draft before typing `approve`. |

<details>
<summary><strong>Read the API in request order</strong></summary>

Follow [the endpoints](03-crewai-lab/app/api.py), [request models](03-crewai-lab/app/models.py) and [SQLite storage](03-crewai-lab/app/store.py) together.

| Request | Purpose |
| --- | --- |
| `GET /health` | Check which mode is active. |
| `POST /runs` | Submit `{"question":"Eligibility?"}`. Save the returned `id`. |
| `GET /runs/{run_id}` | Load the stored draft and trace using that ID. |
| `POST /runs/{run_id}/review` | Send `{"action":"approve"}` or `{"action":"reject","note":"Please verify the source"}`. A second review returns HTTP 409. |
| `GET /metrics` | Read the number of stored runs by status. |

The counter in Lab 01 persists flow state. The web app stores a completed run for review in `data/runs.db`. A crash before that save can require resubmitting the question.

</details>

[↑ Start here](#start-here)

## Advanced labs

**Labs 07–12** · [Menu](04-crewai-advanced/run.py) · [Detailed exercises](04-crewai-advanced/docs/LEARN.md) · [Monitoring walkthrough](04-crewai-advanced/docs/MONITORING.md)

Run these inside `04-crewai-advanced` with its environment active. For a guided menu, run `python run.py`.

| Lab | Command | What to check |
| --- | --- | --- |
| [07 · Model Context Protocol](04-crewai-advanced/labs/l07_mcp.py) | `python -m labs.l07_mcp` | The client discovers `eligibility` and `checklist` on a [local server](04-crewai-advanced/labs/mcp_server.py). The default profile receives `shortlist` and a document list. |
| [08 · Scoped memory](04-crewai-advanced/labs/l08_memory.py) | `python -m labs.l08_memory` | Reopen LanceDB, check that student B cannot recall A's private item, update it and delete just that ID. Expect `deleted_count` of 1 and `other_intact` true. |
| [09 · Concurrent crews](04-crewai-advanced/labs/l09_parallel.py) | `python -m labs.l09_parallel` | Compare peak jobs of 1 and 3, then find `TIMEOUT` and `ok` in the same batch. The waits are simulated. Exact timings vary. |
| [10 · Planning and feedback](04-crewai-advanced/labs/l10_training.py) | `python -m labs.l10_training --feedback duration` | Compare `before` and `after` for “six months.” Repeat with `--feedback source` for `[orbit]`. Training saves instructions and leaves model weights unchanged. |
| [12 · Vector RAG](04-crewai-advanced/labs/l12_rag.py) | `python -m labs.l12_rag "Orbit ka stipend aur location?"` | Read `trace` for two searches and a finish. Check `orbit.stipend` and `orbit.location` against [the dataset](04-crewai-advanced/knowledge/internships.json). |
| [11 · Monitoring](04-crewai-advanced/labs/l11_monitor.py) | `python -m labs.l11_monitor` | The API wraps Lab 12. In a second activated terminal run [`python -m labs.traffic`](04-crewai-advanced/labs/traffic.py). Expect three answered requests and one `needs_info`. |

### Keyword vs vector search

**RAG** means retrieval-augmented generation. In these labs, the planner checks what is missing, decides whether to retrieve again, and can stop without an answer. The final text comes directly from retrieved records.

| Decision | [Lab 02 · Handbook](03-crewai-lab/app/knowledge.py) | [Lab 12 · Qdrant](04-crewai-advanced/labs/l12_rag.py) |
| --- | --- | --- |
| What is one chunk? | One non-empty line with an ID, search terms and a fact | One JSON record for an organization and topic |
| How are hits ranked? | Fraction of unique query words matching the tags | Filter by organization, rank by cosine similarity and check for the requested key in the top three |
| How does it know when to stop? | Initial lookup plus at most one extra search | Up to four searches, then a final decision. Repeated or invalid actions stop the run. |
| What counts as success? | A cited draft awaiting human review | An `answered` result whose citations match the evidence and cover explicitly requested known topics |
| What can go wrong? | Missing tags can hide useful facts | The [default encoder](04-crewai-advanced/labs/vectors.py) hashes tokens into 512 dimensions. Unrecognized wording can be missed even when a fact exists. |

**Try these questions in Lab 12.** Predict the result before checking the [retrieval tests](04-crewai-advanced/tests/test_rag.py).

```bash
python -m labs.l12_rag "Orbit and Pine pay"
python -m labs.l12_rag "Pine stack?"
python -m labs.l12_rag "Orbit dress code?"
```

<details>
<summary><strong>Reveal the expected answers and one tricky case</strong></summary>

1. **Orbit and Pine pay** — `pay` maps to `stipend`. Expect Orbit at ₹20,000 and Pine at ₹18,000 per month, each with its own source ID.
2. **Pine stack** — `stack` maps to `skills`. Expect JavaScript, React and SQL from `pine.skills`.
3. **Orbit dress code** — no supported topic matches. Expect `needs_info` and a null answer.
4. **Try “Orbit pay and hostel?”** The offline planner recognizes pay and can miss the unsupported hostel question. A correct citation for the stipend alone does not prove the whole question was answered.

</details>

### Monitor a request

Start Lab 11, open [Swagger UI](http://127.0.0.1:8011/docs) and send `{"question":"Orbit and Pine stipend?"}` to `POST /ask`. Match `X-Request-ID` in the response to `request_id` in the terminal log. Then open [Prometheus metrics](http://127.0.0.1:8011/metrics).

| Question | Inspect |
| --- | --- |
| Did the request fail or simply lack evidence? | `desk_requests_total` separated by `answered`, `needs_info`, `busy` and `error` |
| Is the worker occupied? | `desk_active` |
| How long do accepted requests take? | `desk_latency_seconds_bucket` |
| How many source chunks were returned? | `desk_sources_total` |

For the local Grafana and Prometheus stack, follow the [Docker walkthrough](04-crewai-advanced/docs/MONITORING.md). The [03 Compose file](03-crewai-lab/compose.yaml) serves the review app on port 8000. The [04 Compose file](04-crewai-advanced/compose.yaml) serves the monitoring API on 8011, Prometheus on 9090 and Grafana on 3000. Stop a local Python server before starting its Docker equivalent.

[↑ Start here](#start-here)

## Interview practice

Answer aloud first. For each response, name the file you would open to demonstrate it.

<details>
<summary><strong>1. Why use a Flow if a Crew can already run several tasks?</strong></summary>

A Crew gives agents a specific assignment. A Flow controls when those assignments run. In [PlacementFlow](03-crewai-lab/app/flow.py), the planner can ask for another search. Only the compose route starts the evidence editor. Missing evidence takes a different route.

**Hinglish cue** — Crew kaam karta hai. Flow decide karta hai ki agla kaam kya hai.

</details>

<details>
<summary><strong>2. What makes retrieval agentic here?</strong></summary>

Compare the fixed top-one lookup in [Lab 02](03-crewai-lab/lessons/l02_rag.py) with the loop in [Lab 12](04-crewai-advanced/labs/l12_rag.py). The next query depends on evidence collected so far. The planner can search, finish or abstain. Python enforces the budget even if the planner keeps requesting more searches. Offline decisions follow explicit rules.

</details>

<details>
<summary><strong>3. Can valid JSON still give a wrong answer?</strong></summary>

Yes. `{"ids":["salary_999"]}` has the expected shape. The [citation guard](03-crewai-lab/app/guards.py) still rejects it because the ID never appeared in the retrieved evidence. A valid ID can also be irrelevant, so check coverage and read the cited text.

</details>

<details>
<summary><strong>4. What happens if two reviewers approve the same draft?</strong></summary>

The [SQLite update](03-crewai-lab/app/store.py) includes `WHERE id=? AND status='pending'`. Only the first decision can update a row. The next one receives a conflict. Find `test_simultaneous_reviews` in the [core tests](03-crewai-lab/tests/test_core.py).

</details>

<details>
<summary><strong>5. When should two tasks run concurrently?</strong></summary>

Skills and location can be fetched independently. A writer that needs the research output must wait. [Lab 09](04-crewai-advanced/labs/l09_parallel.py) uses a semaphore to limit active jobs and a timeout per job. Check peak concurrency and results before comparing elapsed time.

</details>

<details>
<summary><strong>6. Does a high similarity score mean the answer is correct?</strong></summary>

The score describes vector similarity. For “Pine pay”, [the search code](04-crewai-advanced/labs/l12_rag.py) filters by organization and checks for `pine.stipend` among the hits. A similar Orbit record would answer a different question. Verify the company, topic and source text separately.

</details>

<details>
<summary><strong>7. What does the training lab actually change?</strong></summary>

[Lab 10](04-crewai-advanced/labs/l10_training.py) runs one feedback iteration. A new crew with the same role can use the saved suggestion. Inspect `data/training/<run-id>/comparison.json` for the before and after text. The evaluator's 8.0 is scripted. Measuring improvement would require unseen examples and an independent rubric.

</details>

<details>
<summary><strong>8. How would you investigate a slow or incomplete answer?</strong></summary>

Start with the request ID and the [monitoring log](04-crewai-advanced/labs/l11_monitor.py). Check the outcome, duration and source count. For `needs_info`, reproduce the question in Lab 12 and read its trace. For `busy`, check concurrent traffic. For slow successful calls, inspect the latency histogram and compare against the same query offline.

</details>

## Tests and troubleshooting

Run `python -m pytest -q` separately in each activated project folder. To investigate one behavior, start with a smaller test.

| Folder | Focused command | What the tests cover |
| --- | --- | --- |
| 03 | `python -m pytest -q -k guardrail_retry` | [Retry after an invalid citation](03-crewai-lab/tests/test_core.py) |
| 03 | `python -m pytest -q tests/test_api.py` | [Resume after restart, rejection and invalid inputs](03-crewai-lab/tests/test_api.py) |
| 04 | `python -m pytest -q tests/test_skills.py` | [MCP, memory, concurrency and training](04-crewai-advanced/tests/test_skills.py) |
| 04 | `python -m pytest -q tests/test_rag.py` | [Source IDs, search budgets and fabricated citations](04-crewai-advanced/tests/test_rag.py) |
| 04 | `python -m pytest -q tests/test_monitor.py` | [API behavior and recovery after errors](04-crewai-advanced/tests/test_monitor.py) |

The tests use scripted responses or mocked provider calls. Passing them checks the tested paths. Evaluate live model quality separately.

### Troubleshooting

| Symptom | First check |
| --- | --- |
| `No module named lessons` or `labs` | Run `pwd` and `ls`. You should see `lessons/` in 03 or `labs/` in 04. Activate that folder's environment and use `python -m`. |
| The wrong Python runs | Use `python -c "import sys; print(sys.executable)"` to locate your interpreter. Check `python --version` for 3.12 in the two labs. |
| Browser cannot connect | Check the terminal for startup errors. Use port 8000 for the review app and 8011 for the monitoring API. |
| A draft has no final answer | Check `status`. A pending draft needs approval. For `needs_info`, inspect the knowledge file or ask a more specific question. |
| Qdrant reports a locked folder | Close the other Lab 12 CLI process using that local database. Lab 11 uses a separate in-memory index. |
| An API key seems to be missing | Return to [offline setup](#run-locally) first. For live mode, verify the local filename is `.env`, check the model ID and restart the process. |

More help → [Placement Desk API guide](03-crewai-lab/docs/API.md) · [Advanced troubleshooting](04-crewai-advanced/docs/TROUBLESHOOTING.md)

## Credits and related projects

- [Research and Blog Crew](https://github.com/udayrastogi0531/MultiAgent_Research_and_blog_Crew-AI)
- [Multi-Agent Market Research](https://github.com/udayrastogi0531/MultiTasking_Market_Research_Crew)

Course materials belong to their respective authors. See the [original crash course README](01-crash-course/README.md) and [Codebasics copyright notice](01-crash-course/marketing-crew/README.md). The placement scenarios are fictional, single-user teaching demos.

Maintained by [Uday Prakash Rastogi](https://github.com/udayrastogi0531) · [Back to start](#start-here)
