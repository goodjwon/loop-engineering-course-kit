#!/usr/bin/env bash
set -u

failures=0
run_step() {
  local name="$1"
  shift
  printf '== %s ==\n' "$name"
  if "$@"; then
    printf '[PASS] %s\n' "$name"
  else
    printf '[FAIL] %s\n' "$name"
    failures=$((failures + 1))
  fi
}

if [ -f apps/web/package.json ]; then
  run_step 'web lint' bash -lc 'cd apps/web && npm run lint'
  run_step 'web test' bash -lc 'cd apps/web && npm test -- --run'
  run_step 'web build' bash -lc 'cd apps/web && npm run build'
else
  printf '[SKIP] apps/web/package.json not found\n'
fi

if [ -f services/api/pyproject.toml ] || [ -f services/api/requirements.txt ]; then
  run_step 'api tests' bash -lc 'cd services/api && python3 -m pytest'
else
  printf '[SKIP] Python API project not found\n'
fi

if [ "$failures" -gt 0 ]; then
  printf 'Verification failed: %s step(s).\n' "$failures"
  exit 1
fi
printf 'Verification passed.\n'
