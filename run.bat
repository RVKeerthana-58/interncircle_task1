@echo off
REM ==========================================================
REM  run.bat - One-click launcher for Windows
REM  1. Checks Python  2. Creates venv  3. Activates venv
REM  4. Installs dependencies  5. Starts main.py
REM ==========================================================
cd /d "%~dp0"

REM --- 1. Check that Python is installed ---
set PYTHON_CMD=
python --version >nul 2>&1
if %errorlevel%==0 (
    set PYTHON_CMD=python
) else (
    py --version >nul 2>&1
    if %errorlevel%==0 set PYTHON_CMD=py
)

if "%PYTHON_CMD%"=="" (
    echo [ERROR] Python was not found.
    echo Please install Python 3.10 or newer from https://www.python.org/downloads/
    echo and tick "Add Python to PATH" during installation.
    pause
    exit /b 1
)

REM --- 2. Create the virtual environment if it does not exist ---
if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    %PYTHON_CMD% -m venv venv
    if errorlevel 1 (
        echo [ERROR] Could not create the virtual environment.
        pause
        exit /b 1
    )
)

REM --- 3. Activate the virtual environment ---
call "venv\Scripts\activate.bat"

REM --- 4. Install dependencies ---
echo Installing dependencies...
python -m pip install -r requirements.txt --quiet --disable-pip-version-check

REM --- 5. Start the application ---
python main.py

pause
