@echo off
cd /d "%~dp0"
set PYTHONUTF8=1
if not exist ".venv\Scripts\python.exe" (
    py -3.12 -m venv .venv
    if errorlevel 1 goto fail
)
if not exist ".venv\advanced-ready" (
    ".venv\Scripts\python.exe" -m pip install -r requirements-dev.txt -c windows.txt
    if errorlevel 1 goto fail
    ".venv\Scripts\python.exe" -m pip check
    if errorlevel 1 goto fail
    echo installed > ".venv\advanced-ready"
)
".venv\Scripts\python.exe" run.py
if errorlevel 1 goto fail
exit /b 0
:fail
echo Check Python 3.12 x64 and read docs\TROUBLESHOOTING.md
pause
exit /b 1
