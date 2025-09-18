param(
    [switch]$FreshInstall,
    [switch]$NoFrontend,
    [switch]$NoBackend
)

$ErrorActionPreference = 'Stop'

# Resolve project root
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ProjectRoot

Write-Host "== AI Medical Prescription Verification: Starter ==" -ForegroundColor Cyan

# 1) Create or reuse venv
if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment (.venv) using py launcher..." -ForegroundColor Yellow
    py -3.13 -m venv .venv
}

$Python = Join-Path $ProjectRoot ".venv/Scripts/python.exe"

# 2) Upgrade pip and install requirements if needed
if ($FreshInstall -or -not (Test-Path ".venv/installed.ok")) {
    Write-Host "Upgrading pip and installing dependencies..." -ForegroundColor Yellow
    & $Python -m pip install --upgrade pip
    & $Python -m pip install -r requirements.txt
    New-Item -ItemType File -Path ".venv/installed.ok" -Force | Out-Null
}

# 3) Export API_BASE_URL for Streamlit to find the backend (allow override)
if (-not $env:API_BASE_URL) { $env:API_BASE_URL = "http://127.0.0.1:8000" }

# 4) Start backend (Uvicorn) unless suppressed
if (-not $NoBackend) {
    Write-Host "Starting FastAPI backend at http://127.0.0.1:8000 ..." -ForegroundColor Green
    $backendCmd = "$Python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload"
    Start-Process -NoNewWindow -PassThru powershell -ArgumentList "-NoLogo", "-NoProfile", "-Command", $backendCmd | Out-Null

    # Wait until backend is responsive (health endpoint), up to ~30 seconds
    $maxAttempts = 30
    $attempt = 0
    while ($attempt -lt $maxAttempts) {
        try {
            $resp = Invoke-WebRequest -Uri "http://127.0.0.1:8000/health" -UseBasicParsing -TimeoutSec 2 -ErrorAction Stop
            if ($resp.StatusCode -eq 200) { break }
        } catch { }
        Start-Sleep -Seconds 1
        $attempt++
    }
    if ($attempt -ge $maxAttempts) {
        Write-Host "Warning: Backend did not respond in time. Frontend may fail to connect." -ForegroundColor Yellow
    }
}

# 5) Start Streamlit frontend unless suppressed
if (-not $NoFrontend) {
    Write-Host "Starting Streamlit frontend at http://127.0.0.1:8501 ..." -ForegroundColor Green
    $frontendCmd = "$Python -m streamlit run app/frontend/app.py --server.port 8501 --server.address 127.0.0.1"
    Start-Process powershell -ArgumentList "-NoLogo", "-NoProfile", "-Command", $frontendCmd | Out-Null
    Write-Host "All set! Open http://127.0.0.1:8501 to use the app." -ForegroundColor Cyan
} else {
    Write-Host "Frontend launch suppressed via -NoFrontend. Backend URL: $($env:API_BASE_URL)" -ForegroundColor Cyan
}
