@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    py -3.12 -m venv .venv
    if errorlevel 1 goto fail
)
".venv\Scripts\python.exe" -m pip install -r requirements-dev.txt -c windows-py312.txt
if errorlevel 1 goto fail
echo Open http://127.0.0.1:8000 once you see Application startup complete.
".venv\Scripts\python.exe" -m uvicorn app.api:app --host 127.0.0.1 --port 8000
if errorlevel 1 goto fail
exit /b 0
:fail
echo Check Python 3.12, internet access, and the error above. See README.md.
pause
exit /b 1
