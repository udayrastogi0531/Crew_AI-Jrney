# Common fixes

| Symptom | Action |
|---|---|
| Windows launcher closes | Open terminal in extracted folder. Run `py -3.12 --version` and `cmd /c start_windows.bat` to see the error |
| Package import fails | Check VS Code selected interpreter. Use `.\.venv\Scripts\python.exe -m pip check` and reinstall with `.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt -c windows.txt` |
| Module not found | Project root se `python -m labs.l07_mcp` chalao. Individual Python file ko directly run karne par relative imports fail ho sakte hain |
| MCP child fails | Confirm MCP package is installed in the same venv. Leave stdout free of custom prints. Test `python -m pytest -q -k mcp` |
| Memory records missing | Check scope, category and source together. Each practice run uses a new directory |
| Training shows a different result | Check feedback choice and role. Never download or open unknown pickle artifacts |
| Qdrant folder locked | Close the other CLI process first. Local disk index allows one process. Monitoring server uses independent in-memory data |
| Ollama request fails | Confirm Ollama is listening locally and `ollama list` includes `nomic-embed-text`. Remove `--ollama` to return to hash vectors |
| Groq request fails | Verify .env filename, key, model ID, JSON support and quota. Try default mode without `--groq` |
| Port 8011 busy | Stop the other local server or this project's Compose stack before switching modes |
| Warnings in tests | CrewAI and dependencies emit deprecation warnings. Read final pass/fail count. Use `python -m pytest -q --disable-warnings` for concise output |

## Clean practice

All internship data is fictional. Practice results stay in `data/` and CrewAI may create additional local history. Keep `.env`, training files and database folders out of version control. No provider API key is required to run the test suite.
