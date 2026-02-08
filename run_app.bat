@echo off
REM ============================================================================
REM Mutual Fund Portfolio Analyzer - Windows Startup Script
REM ============================================================================
REM This batch script makes it easy to run the app from Windows
REM
REM Usage: Double-click this file to run the app
REM        (After initial setup with quickstart.py)
REM ============================================================================

REM Set title
title MF Portfolio Analyzer

REM Print header
echo.
echo ============================================================================
echo   ^| Mutual Fund Portfolio Analyzer
echo   ^| Loading...
echo ============================================================================
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo ERROR: Virtual environment not found!
    echo.
    echo Please run quickstart.py first:
    echo   python quickstart.py
    echo.
    pause
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Check if streamlit is installed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo ERROR: Streamlit not installed!
    echo.
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Run the app
echo.
echo ============================================================================
echo   Starting Streamlit application...
echo   
echo   App URL: http://localhost:8501
echo   
echo   Press Ctrl+C to stop the app
echo ============================================================================
echo.

python -m streamlit run app.py

REM Pause if error occurred
if errorlevel 1 (
    echo.
    echo ERROR: App failed to start
    echo Check error messages above
    pause
)
