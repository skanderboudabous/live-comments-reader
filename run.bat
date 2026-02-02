@echo off
REM TikTok Live Comment Catcher - Windows launcher
REM Usage: run.bat @username
REM        run.bat @username --export comments.json
REM        run.bat @username --check-only

set "ROOT=%~dp0"
cd /d "%ROOT%"

if not exist "venv\Scripts\python.exe" (
    echo Creating virtual environment...
    py -3 -m venv venv 2>nul || python -m venv venv 2>nul || python3 -m venv venv 2>nul
    if errorlevel 1 (
        echo Install Python 3.10+ from https://www.python.org/downloads/
        exit /b 1
    )
)

call venv\Scripts\activate.bat
pip install -q -r requirements.txt
python live_comment_catcher.py %*
