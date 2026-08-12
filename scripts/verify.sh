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

# 프로젝트별 데이터 검증: 해당 데이터 파일이 있을 때만 실행한다.
if [ -f data/disclosures.json ]; then
  run_step 'project 1 data' python3 scripts/labs/check-p1.py data/disclosures.json
else
  printf '[SKIP] data/disclosures.json not found\n'
fi

if [ -f data/companies.json ] && [ -f data/revenues.json ]; then
  run_step 'project 2 data' python3 scripts/labs/check-p2.py data/companies.json data/revenues.json
else
  printf '[SKIP] project 2 data not found\n'
fi

latest_market="$(ls data/market/*.csv 2>/dev/null | sort | tail -1)"
if [ -n "$latest_market" ]; then
  run_step 'project 3 data' python3 scripts/labs/check-p3.py "$latest_market"
else
  printf '[SKIP] data/market/*.csv not found\n'
fi

if [ -f data/observations.json ]; then
  run_step 'project 4 data' python3 scripts/labs/check-p4.py data/observations.json
else
  printf '[SKIP] data/observations.json not found\n'
fi

# 테스트 스위트가 구성된 경우 실행한다.
if [ -d tests ]; then
  run_step 'pytest' python3 -m pytest
else
  printf '[SKIP] tests/ not found\n'
fi

# 정적 사이트 필수 파일 확인
if [ -f index.html ]; then
  run_step 'static entry' test -s index.html
else
  printf '[SKIP] index.html not found (초안 구현 강의에서 생성)\n'
fi

if [ "$failures" -gt 0 ]; then
  printf 'verification failed: %d step(s)\n' "$failures"
  exit 1
fi
printf 'verification passed\n'
