$ErrorActionPreference = "Stop"
$failures = @()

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

# 프로젝트별 데이터 검증: 해당 데이터 파일이 있을 때만 실행한다.
if (Test-Path "data/disclosures.json") {
    Run-Step "project 1 data" { python scripts/labs/check-p1.py data/disclosures.json }
} else { Write-Host "[SKIP] data/disclosures.json not found" }

if ((Test-Path "data/companies.json") -and (Test-Path "data/revenues.json")) {
    Run-Step "project 2 data" { python scripts/labs/check-p2.py data/companies.json data/revenues.json }
} else { Write-Host "[SKIP] project 2 data not found" }

$latestMarket = Get-ChildItem "data/market/*.csv" -ErrorAction SilentlyContinue |
    Sort-Object Name | Select-Object -Last 1
if ($latestMarket) {
    Run-Step "project 3 data" { python scripts/labs/check-p3.py $latestMarket.FullName }
} else { Write-Host "[SKIP] data/market/*.csv not found" }

if (Test-Path "data/observations.json") {
    Run-Step "project 4 data" { python scripts/labs/check-p4.py data/observations.json }
} else { Write-Host "[SKIP] data/observations.json not found" }

if (Test-Path "tests") {
    Run-Step "pytest" { python -m pytest }
} else { Write-Host "[SKIP] tests/ not found" }

if (Test-Path "index.html") {
    Run-Step "static entry" { if ((Get-Item "index.html").Length -eq 0) { throw "empty index.html" } }
} else { Write-Host "[SKIP] index.html not found (초안 구현 강의에서 생성)" }

if ($failures.Count -gt 0) {
    Write-Host "verification failed: $($failures.Count) step(s)"
    exit 1
}
Write-Host "verification passed"
