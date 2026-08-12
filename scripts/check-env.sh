#!/usr/bin/env bash
set -u

ok=1
check_command() {
  local name="$1"
  shift
  if command -v "$name" >/dev/null 2>&1; then
    printf '[OK] %s - ' "$name"
    "$name" "$@" 2>&1 | head -n 1
  else
    printf '[MISSING] %s\n' "$name"
    ok=0
  fi
}

printf 'Loop Engineering lab environment check\n'
printf '%s\n' '--------------------------------------'
check_command git --version
check_command gh --version
check_command node --version
check_command npm --version

if command -v python3 >/dev/null 2>&1; then
  printf '[OK] python3 - '
  python3 --version
elif command -v python >/dev/null 2>&1; then
  printf '[OK] python - '
  python --version
else
  printf '[MISSING] Python\n'
  ok=0
fi

if command -v codex >/dev/null 2>&1; then
  printf '[OPTIONAL OK] codex CLI - '
  codex --version 2>&1 | head -n 1
else
  printf '[OPTIONAL] codex CLI not found; desktop app only is acceptable.\n'
fi

if command -v gh >/dev/null 2>&1; then
  gh auth status || true
fi

if [ "$ok" -eq 1 ]; then
  printf 'Environment check passed.\n'
  exit 0
fi
printf 'Environment check found missing required commands.\n'
exit 1
