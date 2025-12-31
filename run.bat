@echo off
REM Git Auto Push Lala - Quick Run Script

cd /d "%~dp0"

REM Check if PySide6 is installed
pip show PySide6 >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Run the application
python main.py
