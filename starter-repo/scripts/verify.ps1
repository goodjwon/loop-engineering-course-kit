$ErrorActionPreference = "Stop"
$failures = @()

function Invoke-InDirectory {
    param([string]$Path, [scriptblock]$Command)
    Push-Location $Path
    try { & $Command }
    finally { Pop-Location }
}

function Run-Step {
    param([string]$Name, [scriptblock]$Command)
    Write-Host "== $Name =="
    try {
        $global:LASTEXITCODE = 0
        & $Command
        if ($LASTEXITCODE -ne 0) { throw "exit code $LASTEXITCODE" }
        Write-Host "[PASS] $Name"
    } catch {
        Write-Host "[FAIL] $Name - $_"
        $script:failures += $Name
    }
}

if (Test-Path "apps/web/package.json") {
    Run-Step "web lint" { Invoke-InDirectory "apps/web" { npm run lint } }
    Run-Step "web test" { Invoke-InDirectory "apps/web" { npm test -- --run } }
    Run-Step "web build" { Invoke-InDirectory "apps/web" { npm run build } }
} else { Write-Host "[SKIP] apps/web/package.json not found" }

$python = if (Get-Command py -ErrorAction SilentlyContinue) { "py" } elseif (Get-Command python -ErrorAction SilentlyContinue) { "python" } else { $null }
if ((Test-Path "services/api/pyproject.toml") -or (Test-Path "services/api/requirements.txt")) {
    if (-not $python) {
        Write-Host "[FAIL] api tests - Python not found"
        $failures += "api tests"
    } else {
        Run-Step "api tests" { Invoke-InDirectory "services/api" { & $python -m pytest } }
    }
} else { Write-Host "[SKIP] Python API project not found" }

if ($failures.Count -gt 0) {
    Write-Host "Verification failed: $($failures -join ', ')"
    exit 1
}
Write-Host "Verification passed."
