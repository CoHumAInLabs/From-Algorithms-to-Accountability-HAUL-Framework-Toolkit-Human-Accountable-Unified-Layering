@echo off
REM A2A Framework Toolkit Launcher Script for Windows

echo ==================================
echo A2A Framework Exploration Toolkit
echo ==================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed.
    echo Please install Python 3.8 or higher and try again.
    pause
    exit /b 1
)

echo Python version:
python --version
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created.
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/update dependencies
echo Installing dependencies...
python -m pip install -q --upgrade pip
pip install -q -r requirements.txt

echo.
echo Dependencies installed successfully.
echo.

REM Launch Streamlit
echo Starting A2A Framework Toolkit...
echo The toolkit will open in your browser at http://localhost:8501
echo.
echo Press Ctrl+C to stop the toolkit.
echo.

streamlit run app.py

REM Deactivate virtual environment on exit
deactivate
