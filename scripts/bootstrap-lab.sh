#!/usr/bin/env bash
set -euo pipefail

target="${1:-loop-engineering-labs}"
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
kit_root="$(cd "$script_dir/.." && pwd)"

if [ -e "$target" ]; then
  printf 'Target already exists: %s\n' "$target" >&2
  exit 1
fi

mkdir -p \
  "$target/data" \
  "$target/staging" \
  "$target/fixtures" \
  "$target/docs/memory" \
  "$target/docs/verification" \
  "$target/scripts/labs" \
  "$target/logs/automation" \
  "$target/reports" \
  "$target/.github"

cp "$kit_root/templates/AGENTS.md" "$target/AGENTS.md"
cp "$kit_root/templates/PRD.md" "$target/docs/PRD.md"
cp "$kit_root/templates/DECISIONS.md" "$target/docs/decisions.md"
cp "$kit_root/templates/MEMORY.md" "$target/docs/memory/project-state.md"
cp "$kit_root/templates/VERIFICATION.md" "$target/docs/verification/latest.md"
cp "$kit_root/templates/DATA_SOURCE_REGISTER.md" "$target/docs/data-sources.md"
cp "$kit_root/templates/PULL_REQUEST_TEMPLATE.md" "$target/.github/pull_request_template.md"
cp "$kit_root/starter-repo/docs/automation.md" "$target/docs/automation.md"
cp "$kit_root/scripts/check-env.sh" "$target/scripts/check-env.sh"
cp "$kit_root/scripts/check-env.ps1" "$target/scripts/check-env.ps1"
cp "$kit_root/scripts/verify.sh" "$target/scripts/verify.sh"
cp "$kit_root/scripts/verify.ps1" "$target/scripts/verify.ps1"
cp "$kit_root"/scripts/labs/check-p*.py "$target/scripts/labs/"
chmod +x "$target/scripts/check-env.sh" "$target/scripts/verify.sh"
cp -R "$kit_root/fixtures/." "$target/fixtures/"

cat > "$target/.gitignore" <<'EOF'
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
EOF

cat > "$target/.env.example" <<'EOF'
DATA_MODE=fixture
EOF

# 빈 디렉터리도 커밋되도록 placeholder를 둔다
touch "$target/logs/automation/.gitkeep" "$target/staging/.gitkeep" \
  "$target/reports/.gitkeep" "$target/data/.gitkeep"

cp "$kit_root/starter-repo/README.md" "$target/README.md"

(
  cd "$target"
  git init -b main
)
printf 'Created %s\n' "$target"
printf 'Next: open labs/README.md in the kit and follow the workbook for your lecture.\n'
