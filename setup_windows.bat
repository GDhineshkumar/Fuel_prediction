@echo off
echo ========================================
echo FuelBlend AI - Windows Setup Script
echo ========================================
echo.

echo Checking prerequisites...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)
echo ✓ Python is installed

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js 18 or higher from https://nodejs.org
    pause
    exit /b 1
)
echo ✓ Node.js is installed

echo.
echo Setting up Backend...
cd Backend

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment and install dependencies
echo Activating virtual environment and installing dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt

REM Setup database
echo Setting up database...
python setup_database.py

echo.
echo Backend setup complete!
echo.

echo Setting up Frontend...
cd ..\Frontend

REM Install Node.js dependencies
echo Installing Node.js dependencies...
npm install

echo.
echo Frontend setup complete!
echo.

echo ========================================
echo Setup completed successfully!
echo ========================================
echo.
echo To start the application:
echo 1. Start MySQL server
echo 2. Run: python start_application.py
echo.
echo Or start manually:
echo - Backend: cd Backend && venv\Scripts\activate && uvicorn app.main:app --reload
echo - Frontend: cd Frontend && npm run dev
echo.
pause 