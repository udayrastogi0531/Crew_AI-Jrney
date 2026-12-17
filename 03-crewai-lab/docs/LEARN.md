# Six experiments · code ke saath samjho

Saare commands root se run karo. Pehle predict karo kya hoga, phir code run karke trace dekho. Example ka goal hai ki tum har design decision interview mein explain kar pao.

## 01 · Flow aur state

**Question** — Crew aur Flow mein kya difference hai?

Crew ek specific kaam ke liye agents aur tasks ko organize karta hai. Flow decide karta hai ki kaunsa kaam kab hoga. LangGraph mein agar tum state aur conditional edges use kar chuke ho, yahan `self.state` aur `@router` se similar idea samajh sakte ho.

`python -m lessons.l01_state` mein `@start()` visits increment karta hai. Router string return karta hai. Matching listener run hota hai. `@persist` SQLite mein snapshot save karta hai. Same ID se dobara kickoff karne par first method phir execute hota hai, lekin count pehle wale snapshot se load hota hai. Output `Saved visits = 2`.

**Try** — second kickoff se `inputs={"id": first.state.id}` hatao. Nayi ID se count 1 hoga aur assertion intentionally fail hoga. Change undo karna.

Main app mein `Run` Pydantic model hai. `question` input hai, `evidence` retrieved chunks hain, `events` trace hai. Main app ka `Store` completed draft ko save karta hai. Ye har method ka checkpoint nahi leta. Crash agar draft save hone se pehle ho, question dobara submit karna padega.

## 02 · Knowledge aur Agentic RAG

`python -m lessons.l02_rag` chalao. `app/knowledge.py` mein har non-empty line ek chunk hai. Format hai `id | search keywords | original fact`. CrewAI `StringKnowledgeSource` aur `Knowledge` data ko custom `BaseKnowledgeStorage` mein daalte hain. Index small hai, isliye har run mein rebuild hota hai.

For `Stipend aur location kya hai?` there are five distinct words. Both relevant rows match one word, so each scores 1/5. Ties sort by ID. Top-1 mein `location` aata hai. Planner missing topic `stipend` ko second query banata hai. Editor retrieved IDs choose karta hai. Python original excerpts aur line numbers jodta hai.

| Step | State mein change |
|---|---|
| retrieve | location |
| plan | search |
| retrieve | location, stipend |
| plan | answer |
| guard | draft ready, final empty |
| review | approval par final ready |

Groq mode mein LLM evidence dekhkar `answer`, `search` ya `abstain` choose karta hai. Offline mode mein `practice_plan` predictable rules use karta hai. Dono mein maximum do retrieval rounds hain. Agar fixed list mein 3 facts chahiye toh top-3 bhi kaafi ho sakta hai. Agent ka extra call tab useful hai jab second query pehli evidence dekhkar decide karni ho.

**Try** — pehle `Dress code?` pucho. Phir `knowledge/drive.txt` ki last line ke baad ye fictional row add karo.

```text
dress | dress code attire outfit | Wear business casual clothes for the demo interview.
```

Local Python server mein next run new line read karega. Docker use kar rahe ho toh rebuild karo. Ab `dress` citation dekho. Regression test dress code ko missing maanta hai, isliye exercise ke baad row remove karo ya expected answer update karo.

**Limit** — keyword overlap synonyms aur negation miss kar sakta hai. `Stipend and free food?` ka partial answer aa sakta hai. Human ko har sub-question verify karna hai. Next experiment mein `LocalIndex.search` ko vector retrieval se replace karo aur same cases pe compare karo.

## 03 · Structured output aur guardrail

`python -m lessons.l03_guards` ke teen cases dekho.

| Model output | Check | Expected |
|---|---|---|
| `{"ids":[]}` | Pydantic minimum length | Blocked |
| `{"ids":["salary_999"]}` | ID retrieved evidence mein hai? | Blocked |
| `{"ids":["stipend"]}` | Shape aur citation dono valid | Original text |

`app/agents.py` mein `output_pydantic` structure set karta hai. `citation_guard` invalid ID par feedback deta hai. `guardrail_max_retries=1` ek correction allow karta hai. `python -m pytest -q -k guardrail_retry` real Crew task ko pehle invalid, phir valid ID deta hai. Ye retry network timeout se different hai.

**Interview point** — schema valid hone se source correct prove nahi hota. Exact copy fabricated numbers ko rokta hai, lekin outdated document ya irrelevant source ab bhi possible hai.

## 04 · Human-in-the-loop

`python -m lessons.l04_review` mein Enter dabao. Terminal mein printed resume command copy karke run karo. Is baar `reject` aur ek reason do. Record ka `final` empty hi rahega.

`app/store.py` mein SQL condition `WHERE id=? AND status='pending'` dhyan se dekho. Do reviewers same time pe click karein toh ek hi update successful hoga. Second request ko HTTP 409 milta hai. Is lab mein review decision API aur SQLite manage karte hain. Koi server thread human ke wait mein blocked nahi rehta.

**Try** — do browser tabs mein same ID load karo. Pehle tab mein approve, dusre mein reject karo. Reload karke saved decision check karo.

## 05 · Testing aur observability

`python -m lessons.l05_evaluate` exact evidence set aur status compare karta hai. Ye curated offline examples hain. Inka result live LLM quality measure nahi karta.

- `tests/test_core.py` rank, validation, retry budget, simulated Groq HTTP aur concurrent review check karta hai.
- `tests/test_api.py` bad input, restart, approval, rejection, token aur error handling cover karta hai.
- `Run.events` mein har step ka application-level time hai. Plan aur guard timing mein associated Crew kickoff bhi included hai. Review time mein human ke wait ka duration included nahi hai.
- `GET /metrics` saved runs ki status counts deta hai. Failed requests database mein save nahi hoti. Server log mein failure type dekho.

**Try** — `CASES` mein `("Jagah?", {"location"})` add karo. Alias mapping hata kar test run karo. Regression dikhe toh mapping restore karo. Phir same live question manually run karke latency aur citations compare karo.

## 06 · FastAPI aur Docker

Local app aur container dono mein `app.api:app` entry point hai. Browser POST se draft banata hai. Review ek separate POST hai. Docker image dependencies aur code package karti hai. Named volume SQLite data ko container recreation ke baad bhi rakhta hai.

**Try** — Compose mode mein pending draft banao, run ID note karo, `docker compose down` aur `docker compose up -d` run karo. Health ready hone par ID load karo. Python local DB aur container volume ko mix mat karna.

## Further reading

[CrewAI Flows](https://docs.crewai.com/en/concepts/flows) · [Knowledge](https://docs.crewai.com/en/concepts/knowledge) · [Tasks and guardrails](https://docs.crewai.com/en/concepts/tasks) · [Production architecture](https://docs.crewai.com/en/concepts/production-architecture) · [Groq JSON output](https://console.groq.com/docs/structured-outputs)
