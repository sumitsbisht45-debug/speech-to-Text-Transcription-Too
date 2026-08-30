<#
Setup and run the transcription test on Windows PowerShell.

Usage (from project root):
  powershell -NoProfile -ExecutionPolicy Bypass -File transcribe\setup_and_run.ps1

This will:
 - create a venv at .venv if missing
 - install dependencies from transcribe\requirements.txt
 - check for ffmpeg (warn if missing)
 - generate transcribe\spoken.wav via SAPI
 - run the test script transcribe\run_test.py
#>
function Write-ErrAndExit {
    param(
        [string]$msg,
        [int]$code = 1
    )
    Write-Error $msg
    exit $code
}

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectRoot = Split-Path -Parent $scriptDir
Push-Location $projectRoot

Write-Host "1) Ensure Python is available..."
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-ErrAndExit "Python not found on PATH. Install Python 3.8+ and retry."
}

if (-not (Test-Path -Path .venv)) {
    Write-Host "Creating virtual environment .venv..."
    python -m venv .venv
}

Write-Host "Installing dependencies into .venv..."
& .venv\Scripts\python.exe -m pip install --upgrade pip
& .venv\Scripts\python.exe -m pip install -r transcribe\requirements.txt

Write-Host "Checking for ffmpeg (required by pydub for mp3/etc)."
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Warning "ffmpeg not found on PATH. If you only use WAV files this is fine; for MP3 support install ffmpeg and add to PATH."
}

Write-Host "Generating spoken.wav via SAPI..."
powershell -NoProfile -ExecutionPolicy Bypass -File transcribe\generate_spoken.ps1

Write-Host "Running test (transcribe/run_test.py)..."
& .venv\Scripts\python.exe transcribe\run_test.py

if ($LASTEXITCODE -eq 0) {
    Write-Host "All done - test passed."
} else {
    Write-ErrAndExit -msg "Test failed with exit code $LASTEXITCODE" -code $LASTEXITCODE
}

Pop-Location
