# TikTok Live Comment Catcher - PowerShell launcher
# Usage: .\run.ps1 @username
#        .\run.ps1 @username --export comments.json
#        .\run.ps1 @username --check-only

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

$venvPython = Join-Path $Root "venv\Scripts\python.exe"
if (-not (Test-Path $venvPython)) {
    Write-Host "Creating virtual environment..."
    $py = $null
    if (Get-Command py -ErrorAction SilentlyContinue) { $py = "py" }
    elseif (Get-Command python -ErrorAction SilentlyContinue) { $py = "python" }
    elseif (Get-Command python3 -ErrorAction SilentlyContinue) { $py = "python3" }
    if (-not $py) {
        Write-Host "Install Python 3.10+ from https://www.python.org/downloads/"
        exit 1
    }
    & $py -3 -m venv venv
    if ($LASTEXITCODE -ne 0) { & $py -m venv venv }
}

$pip = Join-Path $Root "venv\Scripts\pip.exe"
& $pip install -q -r requirements.txt
& (Join-Path $Root "venv\Scripts\python.exe") (Join-Path $Root "live_comment_catcher.py") @args
