# Crew_AI-Jrney

A place to revisit CrewAI examples, from a single email assistant to a marketing crew with four agents. The two courses live in separate folders so their original code, configuration and notes stay together.

| Folder | Start here | What you’ll find |
| --- | --- | --- |
| [01 · Crash Course](01-crash-course/) | [First notebook](01-crash-course/1_email_agent.ipynb) | Four notebooks, two Python lessons and a marketing project with sample drafts |
| [02 · Masterclass](02-masterclass/) | [21-page PDF](02-masterclass/resources/CrewAI%20MasterClass.pdf) | Class notes and an [HTML study guide](02-masterclass/resources/crewai_masterclass.html) with 17 topics |

## Follow the lessons

Open the notebooks on GitHub to read the code and saved outputs without running a model.

| Step | Example | What to look for |
| --- | --- | --- |
| 1 | [Email agent](01-crash-course/1_email_agent.ipynb) | How the role, goal and task guide an email draft |
| 2 | [Email agent with a tool](01-crash-course/2_email_agent_with_tool.ipynb) | How a custom tool suggests simpler wording for jargon |
| 3 | [Researcher and writer](01-crash-course/3_crew.ipynb) | How the writer gets the first task’s result through `context` |
| 4 | [Research with search](01-crash-course/4_crew_with_tools.ipynb) | Where the researcher gets access to Serper |
| 5 | [YAML configuration](01-crash-course/5_yaml.py) | How Python reads the [agent roles](01-crash-course/config/agents.yaml) and [task prompts](01-crash-course/config/tasks.yaml) |
| 6 | [Memory](01-crash-course/6_memory.py) | How two calls to `kickoff` explore a follow-up question |

**Quick revision in Hinglish.** Agent kaun kaam karega? Task mein kya banana hai? Tool se agent kya kar sakta hai? Lesson 3 mein `context` dekho, phir lesson 6 mein `memory=True`. Pehle example mein ek task ka result doosre task ko milta hai. Doosre mein ek nayi run ke liye purani information relevant ho sakti hai.

## Explore the marketing project

The [marketing crew](01-crash-course/marketing-crew/) uses an AI-powered Excel automation product as its example. Read [crew.py](01-crash-course/marketing-crew/crew.py) alongside the [four roles](01-crash-course/marketing-crew/config/agents.yaml) and [eight tasks](01-crash-course/marketing-crew/config/tasks.yaml).

A useful reading order for the included work is [market research](01-crash-course/marketing-crew/resources/saved_drafts/market_research_report.md), [strategy](01-crash-course/marketing-crew/resources/saved_drafts/marketing_strategy.md), [calendar](01-crash-course/marketing-crew/resources/saved_drafts/content_calendar.md), then [posts](01-crash-course/marketing-crew/resources/saved_drafts/posts/) and [reel script](01-crash-course/marketing-crew/resources/saved_drafts/reels/reel_script_time_savings.md). The saved examples live under `resources/saved_drafts/`. The task prompts request new drafts under `resources/drafts/`.

## Before running locally

Start in `01-crash-course`. The course includes a [Python version](01-crash-course/.python-version), [dependencies](01-crash-course/pyproject.toml), [lockfile](01-crash-course/uv.lock) and [empty key template](01-crash-course/.sample_env). Use local credentials only. The examples reference particular Gemini and embedding models, so check model access before a live run. Calls to external providers may consume quota.

## Related projects

- [Research and Blog Crew](https://github.com/udayrastogi0531/Research_and_blog_Crew-AI)
- [Multi-Agent Market Research](https://github.com/udayrastogi0531/MultiTasking_Market_Research_Crew)

Course materials belong to their respective authors. See the [original crash course README](01-crash-course/README.md) and the [Codebasics copyright notice](01-crash-course/marketing-crew/README.md). This study index is maintained by [Uday Prakash Rastogi](https://github.com/udayrastogi0531).
