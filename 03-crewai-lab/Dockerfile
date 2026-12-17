FROM python:3.12-slim-bookworm
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 HOME=/home/student LAB_DB=/lab/data/runs.db
WORKDIR /lab
COPY requirements.txt linux-py312.txt ./
RUN apt-get update && apt-get install -y --no-install-recommends libstdc++6 libgomp1 && rm -rf /var/lib/apt/lists/*
RUN python -m pip install --no-cache-dir -r requirements.txt -c linux-py312.txt && \
    useradd --create-home --uid 10001 student && mkdir /lab/data && chown student:student /lab/data
COPY app/ ./app/
COPY knowledge/ ./knowledge/
USER student
EXPOSE 8000
HEALTHCHECK --start-period=35s --interval=30s --timeout=5s --retries=3 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)"
CMD ["python", "-m", "uvicorn", "app.api:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]
