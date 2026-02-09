@echo off
REM Network Monitor Launch Script for Windows

echo Starting Network Monitor...
echo Note: For full connection details, you may need to run as Administrator
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    echo Please install Python 3.6 or higher from python.org
    pause
    exit /b 1
)

REM Check if dependencies are installed
python -c "import PyQt5, psutil" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Launch the application
python main.py
