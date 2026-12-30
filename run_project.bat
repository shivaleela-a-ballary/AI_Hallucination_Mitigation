@echo off
title AI Hallucination Mitigation System - Launcher
cd /d "%~dp0"

echo =========================================================
echo   AI Hallucination Mitigation System (1-Click Launcher)
echo =========================================================
echo.

REM ---------------------------------------------------------
REM 1. Locate Python (supports both "python" and "py -3")
REM ---------------------------------------------------------
set "SYS_PY="
where python >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set "SYS_PY=python"
) else (
    where py >nul 2>&1
    if %ERRORLEVEL% EQU 0 set "SYS_PY=py -3"
)

if not defined SYS_PY (
    echo [ERROR] Python 3.10+ was not found on PATH.
    echo Please install Python from https://www.python.org/downloads/
    echo ^(Check "Add python.exe to PATH" during installation.^)
    echo.
    pause
    exit /b 1
)

REM ---------------------------------------------------------
REM 2. Locate Node.js / npm
REM ---------------------------------------------------------
where npm >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Node.js / npm was not found on PATH.
    echo Please install Node.js LTS from https://nodejs.org/
    echo.
    pause
    exit /b 1
)

REM ---------------------------------------------------------
REM 3. Set up Python virtual environment (first run only)
REM ---------------------------------------------------------
set "PY_EXE=venv\Scripts\python.exe"
if not exist "%PY_EXE%" (
    echo [Setup 1/4] Creating Python virtual environment in venv\ ...
    %SYS_PY% -m venv venv
    if %ERRORLEVEL% NEQ 0 (
        echo [ERROR] Failed to create virtual environment.
        pause
        exit /b 1
    )
)

REM Check whether backend dependencies are installed
"%PY_EXE%" -c "import importlib.util, sys; pkgs=['fastapi','uvicorn','pydantic','dotenv','sentence_transformers','transformers','faiss','rank_bm25','pypdf','scipy','truststore']; sys.exit(0 if all(importlib.util.find_spec(p) for p in pkgs) else 1)" >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [Setup 2/4] Installing backend Python dependencies ^(first run takes a few minutes^)...
    "%PY_EXE%" -m pip install --upgrade pip
    "%PY_EXE%" -m pip install -r backend\requirements.txt
    if %ERRORLEVEL% NEQ 0 (
        echo [ERROR] Failed to install backend dependencies.
        pause
        exit /b 1
    )
) else (
    echo [Setup 2/4] Backend dependencies already installed.
)

REM ---------------------------------------------------------
REM 4. Create backend\.env from template if missing
REM ---------------------------------------------------------
if not exist "backend\.env" (
    if exist "backend\.env.example" (
        echo [Setup 3/4] Creating backend\.env from backend\.env.example ...
        copy /Y "backend\.env.example" "backend\.env" >nul
        echo            ^(Edit backend\.env later if you want to add OPENAI_API_KEY or MONGODB_URI.^)
    )
) else (
    echo [Setup 3/4] backend\.env found.
)

REM ---------------------------------------------------------
REM 5. Install frontend packages (first run only)
REM ---------------------------------------------------------
if not exist "frontend\node_modules" (
    echo [Setup 4/4] Installing frontend packages ^(npm install^)...
    pushd frontend
    call npm install
    if %ERRORLEVEL% NEQ 0 (
        popd
        echo [ERROR] Failed to install frontend dependencies.
        pause
        exit /b 1
    )
    popd
) else (
    echo [Setup 4/4] Frontend packages already installed.
)

echo.
echo [1/2] Launching FastAPI Backend on http://127.0.0.1:8000 ...
start "Backend - FastAPI" cmd /k "title Backend API && cd /d ""%~dp0"" && venv\Scripts\python.exe -m uvicorn api.app:app --app-dir backend --host 127.0.0.1 --port 8000 --reload"

echo [2/2] Launching Frontend on http://localhost:8080 ...
start "Frontend - Vite" cmd /k "title Frontend UI && cd /d ""%~dp0frontend"" && npm run dev"

echo.
echo =========================================================
echo   Both services are starting in separate windows!
echo   - Frontend UI: http://localhost:8080
echo   - Backend API: http://127.0.0.1:8000
echo   - API Docs:    http://127.0.0.1:8000/docs
echo.
echo   Note: First backend startup may take 30-60s while
echo   Hugging Face model weights download/load.
echo =========================================================
ping 127.0.0.1 -n 6 >nul
start "" http://localhost:8080
