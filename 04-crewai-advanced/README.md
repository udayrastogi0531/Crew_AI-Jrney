# CrewAI Advanced · Labs 07–12

**Placement Desk, part 2** · Python 3.12 · CrewAI 1.15.52 · Hinglish practice guide

Ye six labs standalone hain. Pehli ZIP install ya merge karne ki zaroorat nahi hai. Orbit aur Pine fictional internships hain. Default mode mein API key nahi lagti. Package installation ke liye pehli baar internet chahiye.

## Windows par start karo

1. Python 3.12 x64 with launcher install karo. ZIP extract karke short folder rakho, jaise `D:\CrewAI-Advanced`.
2. **start_windows.bat** double-click karo. Isse local virtual environment banega aur packages install honge. Pehli baar kuch minutes lag sakte hain.
3. Menu mein **7** likhkar Enter karo. Phir 8, 9, 10 aur 12 try karo. Lab 11 ko end mein run karo kyunki woh Lab 12 ke answers ko monitor karta hai.
4. **T** se tests aur **Q** se exit. Lab 11 server ko stop karne ke liye Ctrl+C.

## VS Code / Git Bash

Commands isi folder se chalao jahan `run.py` hai.

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements-dev.txt -c windows.txt
python run.py
```

PowerShell mein activation skip kar sakte ho. First setup ke baad `.\.venv\Scripts\python.exe run.py` chalao. Linux x64 par `python3.12 -m venv .venv`, `source .venv/bin/activate`, phir `python -m pip install -r requirements-dev.txt -c linux.txt`. macOS ke liye constraints hata kar `python -m pip install -r requirements-dev.txt` use karo.

## Study path

| Lab | Command | Output mein kya dekhna hai |
|---|---|---|
| 07 · MCP integration | `python -m labs.l07_mcp` | Local server, tool discovery, shortlist + checklist |
| 08 · Advanced memory | `python -m labs.l08_memory` | LanceDB persistence, private recall, update, targeted delete |
| 09 · Async and parallel | `python -m labs.l09_parallel` | Serial/parallel timing, peak jobs, timeout |
| 10 · Training and planning | `python -m labs.l10_training` | Native Crew planning, one feedback iteration, before/after |
| 12 · Vector Agentic RAG | `python -m labs.l12_rag` | Qdrant cosine search, second query, source IDs |
| 11 · Monitoring | `python -m labs.l11_monitor` | Instrumented FastAPI. Second terminal mein `python -m labs.traffic` |

**Padhna yahan se start karo** → [Concepts aur mini exercises](docs/LEARN.md) · [Monitoring walkthrough](docs/MONITORING.md) · [Troubleshooting](docs/TROUBLESHOOTING.md)

## Offline aur live mein farq

- Actual CrewAI agents, tasks, planning, memory, training, MCP transport, Qdrant queries aur FastAPI execute hote hain. Offline LLM replies aur training evaluator rule-based hain. Lab 09 ka I/O delay simulated hai.
- Lab 12 mein default vectors token hashing se bante hain. Neural embeddings ke liye optional Ollama aur model-based decisions ke liye optional Groq hai. Dono independently use kar sakte ho.
- Lab 11 ka HTTP endpoint hamesha offline planner chalata hai. Browser request se paid API trigger nahi hoti.
- `data/` mein local files banti hain. Real student records, secrets ya third-party pickle files is demo mein mat rakho.

## Lab 12 ke optional modes

Default ko pehle try karo.

```bash
python -m labs.l12_rag "Orbit and Pine pay and location"
python -m labs.l12_rag "Orbit dress code?"
```

**Groq planner** ke liye `.env.example` ko `.env` mein copy karo. `GROQ_API_KEY` apne [Groq console](https://console.groq.com/keys) se set karo. `GROQ_MODEL` mein JSON mode support karne wala available model rakho. Live mode mein questions aur retrieved evidence Groq ko bheje jaate hain. Ek run mein up to four searches aur five planner decisions ho sakte hain. Provider charges, retries aur rate limits apply ho sakte hain.

```bash
python -m labs.l12_rag "Compare Orbit and Pine pay" --groq
```

**Ollama embeddings** ke liye Ollama local service chalao. Pehle model download karo. Default endpoint `127.0.0.1:11434` hai.

```bash
ollama pull nomic-embed-text
python -m labs.l12_rag "Pine skills" --ollama
python -m labs.l12_rag "Orbit stipend and location" --groq --ollama
```

## Run checks

```bash
python -m pytest -q
python -m pytest -q -k training
python -m pytest -q -k retrieval
```

Linux Python 3.12 par local tests run kiye gaye. Groq aur Ollama HTTP calls tests mein simulate hoti hain. Windows dependencies resolve hui hain. Windows execution, live provider responses aur Docker stack ko apne runtime par verify karo. Optional CI workflow Windows, Linux aur Docker checks define karta hai. Isko use karne ke liye extracted folder ka content repository root par rakho.

**Scope** · Local learning project. Isme production monitoring ki techniques hain. Public production deployment ke liye identity, access control, incident notification, backups aur load testing alag se chahiye.
