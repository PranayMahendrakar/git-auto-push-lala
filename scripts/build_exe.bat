@echo off
REM Git Auto Push Lala - Windows Build Script
REM Creates a standalone executable using PyInstaller

echo ========================================
echo   Git Auto Push Lala - Build Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if PyInstaller is installed
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    pip install pyinstaller
)

REM Check if PySide6 is installed
pip show PySide6 >nul 2>&1
if errorlevel 1 (
    echo Installing PySide6...
    pip install PySide6
)

echo.
echo Building executable...
echo.

REM Navigate to project root
cd /d "%~dp0.."

REM Build the executable
pyinstaller ^
    --onefile ^
    --windowed ^
    --name "GitAutoPushLala" ^
    --icon "resources/icon.ico" ^
    --add-data "src;src" ^
    --hidden-import "PySide6.QtCore" ^
    --hidden-import "PySide6.QtGui" ^
    --hidden-import "PySide6.QtWidgets" ^
    main.py

if errorlevel 1 (
    echo.
    echo ERROR: Build failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Build completed successfully!
echo   Output: dist/GitAutoPushLala.exe
echo ========================================
echo.

pause
