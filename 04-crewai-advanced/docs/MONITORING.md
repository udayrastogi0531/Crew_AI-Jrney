# Lab 11 · Monitor a real RAG endpoint

## Step 1 · Local server

Terminal 1 mein `python -m labs.l11_monitor` run karo. [Health](http://127.0.0.1:8011/health) check karo. [Swagger UI](http://127.0.0.1:8011/docs) mein `POST /ask` try karo.

```json
{"question":"Orbit and Pine stipend?"}
```

Expected HTTP 200. Answer mein dono companies ki amount aur source IDs dikhengi. Response header `X-Request-ID` ko terminal log ke `request_id` se match karo. Isse ek request ki investigation hoti hai. App-generated JSON logs mein raw question include nahi hota. Framework logs aur storage ko real user data se pehle independently audit karo.

## Step 2 · Traffic and telemetry

Same project aur virtual environment waale terminal 2 mein `python -m labs.traffic` chalao. Fresh server mein four calls se three answered aur one needs_info milna chahiye. [Metrics endpoint](http://127.0.0.1:8011/metrics) inspect karo.

| Metric | Meaning | Debug use |
|---|---|---|
| `desk_requests_total` | Outcomes by answered, needs_info, busy and error | Missing evidence aur exceptions separately dekho |
| `desk_active` | Gauge of current jobs | Single worker busy hai ya free |
| `desk_latency_seconds_bucket` | Time distribution for accepted jobs | p95 check karo |
| `desk_sources_total` | Total returned sources | Retrieval volume inspect karo |

HTTP 422 input errors request schema validation mein rukte hain. In counters mein include nahi hote. Concurrent second caller ko HTTP 429 mil sakta hai. ID metric label banane se unique time series bahut zyada ho jaati hain. ID logs mein hi rakhi hai.

## Step 3 · Optional Docker Compose stack

Pehle local server Ctrl+C se stop karo. Docker Desktop Linux containers mode chahiye. Root se run karo.

```bash
docker compose config --quiet
docker compose up -d --build
docker compose ps
docker compose logs --tail 40 api
```

- [Grafana dashboard](http://127.0.0.1:3000/d/campusdesk/placement-desk) mein six panels provision hote hain. Local viewer mode enabled hai.
- [Prometheus targets](http://127.0.0.1:9090/targets) mein `crewai` target UP check karo.
- [Alerts](http://127.0.0.1:9090/alerts) API unavailable, elevated errors aur high p95 dikhate hain.
- `python -m labs.traffic` dobara chalao. Scrape interval 10 seconds hai. Rate panels ko multiple scrapes chahiye. Empty graph par first check time range aur recent traffic hai.

**Failure drill** — sirf is local Compose demo mein `docker compose stop api` run karo. Approx one minute plus scrape delay ke baad unavailability alert check karo. `docker compose start api` se restore karo aur health verify karo. Lab finish hone par `docker compose down` run karo.

**Thresholds** — last five minutes mein minimum 10 events ke saath error ratio above 5% ya p95 above 2 seconds continuously 2 minutes tak. Demo thresholds ko real service objective aur typical load ke hisaab se tune karo. Rules alerts generate karte hain. Notification delivery configure nahi ki gayi hai.

**Boundary** — Single process, local-only port bindings, anonymous dashboard viewer, floating monitoring image tags. Shared deployment se pehle pinned image digests, authentication, HTTPS, alert delivery, data retention, multi-worker metric aggregation, readiness probes aur load tests add karo.
