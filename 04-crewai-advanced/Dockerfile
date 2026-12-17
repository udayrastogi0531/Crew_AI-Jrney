FROM python:3.12-slim-bookworm
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 HOME=/home/student
WORKDIR /work
COPY requirements.txt linux.txt ./
RUN apt-get update && apt-get install -y --no-install-recommends libstdc++6 libgomp1 && rm -rf /var/lib/apt/lists/*
RUN python -m pip install --no-cache-dir -r requirements.txt -c linux.txt && useradd -m -u 10001 student
COPY labs/ ./labs/
COPY knowledge/ ./knowledge/
USER student
EXPOSE 8011
HEALTHCHECK --start-period=45s --interval=15s --timeout=5s CMD python -c "import urllib.request;urllib.request.urlopen('http://127.0.0.1:8011/health',timeout=3)"
CMD ["python","-m","uvicorn","labs.l11_monitor:app","--host","0.0.0.0","--port","8011","--workers","1"]
