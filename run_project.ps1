# AI Hallucination Mitigation System - 1-Click Setup & Launcher (PowerShell)
$ErrorActionPreference = "Stop"

Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host "  AI Hallucination Mitigation System (1-Click Launcher)" -ForegroundColor Cyan
Write-Host "=========================================================" -ForegroundColor Cyan

$rootDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $rootDir

# 1. Locate Python
$sysPy = $null
if (Get-Command python -ErrorAction SilentlyContinue) {
    $sysPy = @("python")
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    $sysPy = @("py", "-3")
} else {
    Write-Host "[ERROR] Python 3.10+ was not found on PATH." -ForegroundColor Red
    Write-Host "Install it from https://www.python.org/downloads/ (check 'Add python.exe to PATH')."
    exit 1
}

# 2. Locate npm
if (-not (Get-Command npm -ErrorAction SilentlyContinue)) {
    Write-Host "[ERROR] Node.js / npm was not found on PATH." -ForegroundColor Red
    Write-Host "Install Node.js LTS from https://nodejs.org/"
    exit 1
}

# 3. Create venv if missing
$pyExe = Join-Path $rootDir "venv\Scripts\python.exe"
if (-not (Test-Path $pyExe)) {
    Write-Host "`n[Setup 1/4] Creating Python virtual environment in venv\ ..." -ForegroundColor Yellow
    if ($sysPy.Length -eq 2) {
        & $sysPy[0] $sysPy[1] -m venv venv
    } else {
        & $sysPy[0] -m venv venv
    }
    if ($LASTEXITCODE -ne 0) { throw "Failed to create virtual environment." }
}

# 4. Install backend dependencies if missing
& $pyExe -c "import importlib.util, sys; pkgs=['fastapi','uvicorn','pydantic','dotenv','sentence_transformers','transformers','faiss','rank_bm25','pypdf','scipy','truststore']; sys.exit(0 if all(importlib.util.find_spec(p) for p in pkgs) else 1)" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "[Setup 2/4] Installing backend Python dependencies (first run takes a few minutes)..." -ForegroundColor Yellow
    & $pyExe -m pip install --upgrade pip
    & $pyExe -m pip install -r (Join-Path $rootDir "backend\requirements.txt")
    if ($LASTEXITCODE -ne 0) { throw "Failed to install backend dependencies." }
} else {
    Write-Host "[Setup 2/4] Backend dependencies already installed." -ForegroundColor DarkGray
}

# 5. Copy backend/.env from template if missing
$envPath = Join-Path $rootDir "backend\.env"
$envExample = Join-Path $rootDir "backend\.env.example"
if (-not (Test-Path $envPath) -and (Test-Path $envExample)) {
    Write-Host "[Setup 3/4] Creating backend\.env from backend\.env.example ..." -ForegroundColor Yellow
    Copy-Item $envExample $envPath
} else {
    Write-Host "[Setup 3/4] backend\.env found." -ForegroundColor DarkGray
}

# 6. Install frontend packages if missing
$nodeModules = Join-Path $rootDir "frontend\node_modules"
if (-not (Test-Path $nodeModules)) {
    Write-Host "[Setup 4/4] Installing frontend packages (npm install)..." -ForegroundColor Yellow
    Push-Location (Join-Path $rootDir "frontend")
    npm install
    $npmExit = $LASTEXITCODE
    Pop-Location
    if ($npmExit -ne 0) { throw "Failed to install frontend dependencies." }
} else {
    Write-Host "[Setup 4/4] Frontend packages already installed." -ForegroundColor DarkGray
}

# 7. Launch Backend and Frontend
Write-Host "`n[1/2] Starting FastAPI Backend on http://127.0.0.1:8000 ..." -ForegroundColor Yellow
Start-Process -FilePath "cmd.exe" -ArgumentList "/k title Backend API && cd /d `"$rootDir`" && `"$pyExe`" -m uvicorn api.app:app --app-dir backend --host 127.0.0.1 --port 8000 --reload"

Write-Host "[2/2] Starting Frontend on http://localhost:8080 ..." -ForegroundColor Yellow
Start-Process -FilePath "cmd.exe" -ArgumentList "/k title Frontend UI && cd /d `"$rootDir\frontend`" && npm run dev"

Write-Host "`n=========================================================" -ForegroundColor Green
Write-Host "  Both services are starting in separate windows!" -ForegroundColor Green
Write-Host "  - Frontend UI: http://localhost:8080" -ForegroundColor White
Write-Host "  - Backend API: http://127.0.0.1:8000" -ForegroundColor White
Write-Host "  - API Docs:    http://127.0.0.1:8000/docs" -ForegroundColor White
Write-Host "  Note: First backend startup may take 30-60s while" -ForegroundColor DarkGray
Write-Host "  Hugging Face model weights download/load." -ForegroundColor DarkGray
Write-Host "=========================================================" -ForegroundColor Green

Start-Sleep -Seconds 5
Start-Process "http://localhost:8080"
