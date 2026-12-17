# Code ke saath samjho

Har lab mein pehle expected output predict karo. Phir terminal result aur test compare karo. Last mein bina notes ke interview prompt explain karo.

## 07 · MCP integration

**Open** `labs/mcp_server.py` and `labs/l07_mcp.py`.

FastMCP server do functions expose karta hai. CrewAI ka `MCPClient` ek child Python process start karta hai. Client aur server standard input/output ke through structured messages exchange karte hain. `list_tools()` se names milte hain. `call_tool_result()` se content ke saath error flag bhi milta hai. Context manager close hote hi process clean up hota hai.

Yahan Python controller explicitly tools choose karta hai. Agent ko verified result milta hai. Default student 7.8 CGPA, CSE aur no backlog hai. Expected `shortlist` aur documents ki list hai. Fictional rules hain.

**Experiment** — `demo()` mein `await consult(backlog=True)` try karo. Ab `review` aayega. `cgpa=11` ke saath validation error aana chahiye. Server mein regular print stdout pe add mat karo, protocol disturb ho sakta hai.

**Interview** — Tool discovery aur tool execution mein kya difference hai? Discovery available capabilities aur input schema batati hai. Execution chosen arguments ke saath actual function call karta hai.

## 08 · Advanced memory

**Open** `labs/l08_memory.py` and `labs/vectors.py`.

`Memory.remember` record save karta hai. `scope` logical folder hai, `categories` filter ke liye hain, `importance` priority signal hai. `private=True` ke saath matching `source` dena padta hai. Real app mein source ko authenticated user se derive karo. Caller ko random student ID choose karne dena unsafe hoga.

Memory ka separate object same LanceDB folder dobara open karta hai. `recall(depth="shallow")` direct vector lookup karta hai. Update content badalta hai aur embedding refresh hoti hai. `forget` mein scope ke saath exact ID pass hoti hai. Har execution unique subfolder use karta hai.

**Expected** — `reopened`, `hidden_from_b`, `different_scope`, `updated`, `absent_after_delete` aur `other_intact` true. `deleted_count` exactly 1.

**Experiment** — recall ka category `study` se `sports` karo. Pehle se saved study record match nahi hoga. Change undo karo. Next step mein `recall` ke returned matches ke `score` aur `match_reasons` print karo.

**Interview** — Knowledge handbooks jaise reference facts store karta hai. Memory student ki preference ya prior interactions ko relevant context mein wapas laati hai.

## 09 · Async and parallel execution

**Open** `labs/l09_parallel.py`.

Three independent tasks ko serially aur concurrently run karte hain. `asyncio.TaskGroup` jobs manage karta hai. `Semaphore` ek time par active jobs limit karta hai. `asyncio.sleep` I/O wait simulate karta hai, phir each job apna Crew `akickoff()` se chalata hai. Timer queue se bahar aane ke baad start hota hai.

**Expected** — same answers, serial peak 1, concurrent peak 3. Timeout example mein slow job ka output `TIMEOUT` aur fast ka `ok`. Machine load aur startup overhead ki wajah se timings fixed nahi hain.

**Experiment** — concurrency 2 karo. Teen equal waits ab do batches mein ho sakte hain. Test runtime pe exact ratio assert karne ki jagah peak count aur results verify karo.

**Interview** — Async se I/O waits overlap hote hain. CPU-heavy pure Python workload ki parallel processing ke liye multiple processes consider karo. Is example mein timeout handled hai. Unexpected exception par TaskGroup baaki unfinished jobs cancel kar sakta hai.

## 10 · Agent training and planning

**Open** `labs/l10_training.py`.

1. `planning=True` aur explicit `planning_llm` se Crew har task mein plan append karta hai. Output ke `planned_task` mein ye text inspect karo.
2. Pehle answer mein sirf internship aur location hai.
3. `Crew.train` one iteration run karta hai. `ExampleFeedback` selected correction deta hai. `CoachLLM` uske hisaab se improved output aur structured evaluator result deta hai.
4. Naya Crew same agent role ke saved suggestions load karta hai. `data/training/<run-id>/comparison.json` kholo.

| Feedback | Run command | Expected addition |
|---|---|---|
| Include source | `python -m labs.l10_training --feedback source` | `[orbit]` |
| Include duration | `python -m labs.l10_training --feedback duration` | `for six months` |

**Important** — Training yahan feedback-derived instructions save karti hai. Neural model weights unchanged hain. Evaluator score 8.0 demo fixture hai. Real improvement evaluate karne ke liye unseen questions aur independent scoring rubric chahiye. CrewAI ke generated `.pkl` artifacts sirf trusted local run se use karo. `chdir` process-wide hai, isliye training isolated CLI mein hai.

**Experiment** — Agent ka role sirf final run mein change karne par saved suggestion apply hoti hai ya nahi, predict karke check karo.

## 12 · Vector database-based Agentic RAG

**Open** `knowledge/internships.json`, `labs/vectors.py` and `labs/l12_rag.py`.

Each company ke four chunks hain. Local Qdrant mein vector ke saath org, topic aur original text store hota hai. Default encoder token ko hash karke 512 dimensions mein map karta hai aur normalize karta hai. Explicit alias map `paisa` aur `pay` ko `stipend` mein convert karta hai. Ye baseline paraphrases miss kar sakta hai. Ollama optional neural encoder hai.

**Default question** — Orbit ka stipend aur location?

| Round | Planner decision | Evidence |
|---|---|---|
| 1 | search stipend | `orbit.stipend` |
| 2 | search location | `orbit.location` |
| 3 | finish | Both source IDs |

Planner accumulated evidence dekhkar next action choose karta hai. Org filter doosri company ke chunks exclude karta hai. Cosine search top 3 matching chunks rank karti hai. Requested key in hits mein milna zaroori hai. Final validation missing, repeated aur invented IDs block karti hai. Original text se cited answer assemble hota hai.

**Experiment** — `max_searches=1` ke saath default question ko API function mein call karo. Dono facts available nahi honge, isliye `needs_info`. `tests/test_rag.py` mein budget aur fabricated citation tests dekho.

**Limit** — practice policy known keywords pe depend karti hai. Mixed requests jaise “Orbit pay and hostel?” par unsupported part miss ho sakta hai. Score confidence probability nahi hai. Neural embeddings use karne par bhi offline planner ki vocabulary limited rahegi.

## 11 · Production monitoring techniques

**Open** [Monitoring walkthrough](MONITORING.md). Lab 11 actual Lab 12 pipeline wrap karta hai. Pehle API success aur missing-info examples try karo, phir counters, log ID aur latency histogram inspect karo.

## Official references

[CrewAI MCP](https://docs.crewai.com/en/mcp/overview) · [Memory](https://docs.crewai.com/en/concepts/memory) · [Training](https://docs.crewai.com/en/concepts/training) · [Planning](https://docs.crewai.com/en/concepts/planning) · [Ollama embeddings](https://docs.ollama.com/api/embed) · [Qdrant](https://qdrant.tech/documentation/) · [Prometheus](https://prometheus.io/docs/introduction/overview/)
