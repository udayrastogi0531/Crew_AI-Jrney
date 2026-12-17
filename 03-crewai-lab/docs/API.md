# Placement Desk API

Local base URL is `http://127.0.0.1:8000`. Use [Swagger](http://127.0.0.1:8000/docs) or the PowerShell example below. Swagger assets may require internet. Main UI works without CDN files.

| Method | Resource | Purpose |
|---|---|---|
| GET | `/health` | Server status and selected mode. Does not verify credentials |
| POST | `/runs` | Create one draft or an insufficient-evidence result |
| GET | `/runs/{id}` | Load persisted state and per-step trace |
| POST | `/runs/{id}/review` | Approve or reject one pending draft |
| GET | `/metrics` | Total saved runs grouped by status |

## PowerShell

```powershell
$base = "http://127.0.0.1:8000"
$headers = @{}
# If LAB_TOKEN is configured, set the same value in this shell first.
if ($env:LAB_TOKEN) { $headers["X-Lab-Token"] = $env:LAB_TOKEN }
$run = Invoke-RestMethod -Method Post -Uri "$base/runs" -Headers $headers -ContentType "application/json" -Body '{"question":"Stipend aur location?"}'
$run.events | Format-Table
$run.draft
$run.id
```

Read the cited text. If you agree, run the approval command.

```powershell
$review = Invoke-RestMethod -Method Post -Uri "$base/runs/$($run.id)/review" -Headers $headers -ContentType "application/json" -Body '{"action":"approve"}'
$review.final
Invoke-RestMethod -Uri "$base/metrics" -Headers $headers
```

For rejection, use a fresh pending draft and body `{"action":"reject","note":"Please verify this date"}`. A second decision for the same run returns 409. To try Git Bash, use `python -m lessons.l06_api` while the server runs.

## Troubleshooting

| Symptom | What to check |
|---|---|
| `py` command missing | Install Python 3.12 x64 with Windows launcher, reopen terminal, check `py -3.12 --version` |
| Import error | Open the extracted folder and run `.\.venv\Scripts\python.exe -m pip check`. Use the same Python for install and run |
| PowerShell blocks activation | Run the full path to the venv Python as shown in README. No execution-policy change needed |
| Port already in use | Stop the previous Python server with Ctrl+C or stop this project's Compose stack |
| 401 | Match `LAB_TOKEN` with the UI local token field or `X-Lab-Token` header. Groq key stays server-side |
| 404 | Check run ID and whether you used Docker or local Python for that run |
| 409 | Load the latest run. Completed and insufficient-evidence runs cannot be reviewed |
| 422 | Check question length, valid UUID, action spelling and non-blank rejection note |
| 429 from this lab | One Flow is already active. Wait until it finishes |
| 502 | Check server error type. Try offline first. In Groq mode verify key, JSON mode support, rate limit and model ID. Restart after .env changes |
| `needs_info` | Review the topic tags in knowledge files. Rephrase or add a verified source |
| Browser shows old code | Restart local server. For Docker rebuild using `docker compose up --build` |

## Deployment notes

- The demo binds to localhost. API review is a learning exercise for one user. A shared token does not establish a separate reviewer identity.
- Data contains questions, notes and retrieved text. SQLite is unencrypted. CrewAI may also keep execution history in its user directory. Use fictional examples only.
- For public deployment add HTTPS, user authentication, reviewer permissions, redacted logs, queue workers, retention controls and a shared database. Do not expose this lab as-is.
- The included GitHub Actions workflow runs Python checks on Windows and Linux, then a separate Docker job checks health, draft creation and approval. To use it, the contents of CrewAI-Lab must be at repository root. No GitHub account or cloud service is needed for local practice.
- This package was checked on Linux with Python 3.12. Windows wheel availability was resolved for Python 3.12 x64. Docker and Windows execution still need a compatible runtime. The Groq HTTP test uses a simulated response.
