$ErrorActionPreference = "SilentlyContinue"

function Test-Command {
    param([string]$Name, [string]$VersionArgs)
    $cmd = Get-Command $Name -ErrorAction SilentlyContinue
    if (-not $cmd) {
        Write-Host "[MISSING] $Name"
        return $false
    }
    $version = & $Name $VersionArgs.Split(' ') 2>&1 | Select-Object -First 1
    Write-Host "[OK] $Name - $version"
    return $true
}

Write-Host "Loop Engineering lab environment check"
Write-Host "--------------------------------------"
$all = $true
$all = (Test-Command "git" "--version") -and $all
$all = (Test-Command "gh" "--version") -and $all
$all = (Test-Command "node" "--version") -and $all
$all = (Test-Command "npm" "--version") -and $all

if (Get-Command py -ErrorAction SilentlyContinue) {
    $pythonVersion = & py -V 2>&1
    Write-Host "[OK] py - $pythonVersion"
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $pythonVersion = & python --version 2>&1
    Write-Host "[OK] python - $pythonVersion"
} else {
    Write-Host "[MISSING] Python (py or python)"
    $all = $false
}

if (Get-Command codex -ErrorAction SilentlyContinue) {
    $codexVersion = & codex --version 2>&1 | Select-Object -First 1
    Write-Host "[OPTIONAL OK] codex CLI - $codexVersion"
} else {
    Write-Host "[OPTIONAL] codex CLI not found; desktop app only is acceptable."
}

if (Get-Command gh -ErrorAction SilentlyContinue) {
    & gh auth status 2>&1
}

if ($all) {
    Write-Host "Environment check passed."
    exit 0
}
Write-Host "Environment check found missing required commands."
exit 1
