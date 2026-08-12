param(
    [string]$Target = "loop-engineering-labs"
)
$ErrorActionPreference = "Stop"

if (Test-Path $Target) {
    throw "Target already exists: $Target"
}

$dirs = @(
    "$Target/data",
    "$Target/staging",
    "$Target/fixtures",
    "$Target/docs/memory",
    "$Target/docs/verification",
    "$Target/scripts/labs",
    "$Target/logs/automation",
    "$Target/reports",
    "$Target/.github"
)
foreach ($dir in $dirs) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }

Copy-Item "$PSScriptRoot/../templates/AGENTS.md" "$Target/AGENTS.md"
Copy-Item "$PSScriptRoot/../templates/PRD.md" "$Target/docs/PRD.md"
Copy-Item "$PSScriptRoot/../templates/DECISIONS.md" "$Target/docs/decisions.md"
Copy-Item "$PSScriptRoot/../templates/MEMORY.md" "$Target/docs/memory/project-state.md"
Copy-Item "$PSScriptRoot/../templates/VERIFICATION.md" "$Target/docs/verification/latest.md"
Copy-Item "$PSScriptRoot/../templates/DATA_SOURCE_REGISTER.md" "$Target/docs/data-sources.md"
Copy-Item "$PSScriptRoot/../templates/PULL_REQUEST_TEMPLATE.md" "$Target/.github/pull_request_template.md"
Copy-Item "$PSScriptRoot/../starter-repo/docs/automation.md" "$Target/docs/automation.md"
Copy-Item "$PSScriptRoot/../scripts/check-env.sh" "$Target/scripts/check-env.sh"
Copy-Item "$PSScriptRoot/../scripts/check-env.ps1" "$Target/scripts/check-env.ps1"
Copy-Item "$PSScriptRoot/../scripts/verify.sh" "$Target/scripts/verify.sh"
Copy-Item "$PSScriptRoot/../scripts/verify.ps1" "$Target/scripts/verify.ps1"
Copy-Item "$PSScriptRoot/../scripts/labs/check-p*.py" "$Target/scripts/labs/"
Copy-Item -Recurse "$PSScriptRoot/../fixtures/*" "$Target/fixtures/"

@"
.env
.env.local
.venv/
__pycache__/
node_modules/
dist/
build/
*.db
*.sqlite3
.DS_Store
"@ | Set-Content "$Target/.gitignore"

"DATA_MODE=fixture" | Set-Content "$Target/.env.example"

foreach ($keep in @("logs/automation", "staging", "reports", "data")) {
    New-Item -ItemType File -Path "$Target/$keep/.gitkeep" -Force | Out-Null
}

Copy-Item "$PSScriptRoot/../starter-repo/README.md" "$Target/README.md"

Push-Location $Target
try { git init -b main | Out-Null }
finally { Pop-Location }

Write-Host "Created $Target"
Write-Host "Next: open labs/README.md in the kit and follow the workbook for your lecture."
