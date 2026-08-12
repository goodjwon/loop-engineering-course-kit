#!/usr/bin/env python3
"""프로젝트 3(특징주 분석기) Loop 1 결과 점검 스크립트.

top30 CSV가 33강 계약(상승률 내림차순, 최대 30개, 중복 없음, 거래대금 필수,
동률 시 symbol 오름차순)을 충족하는지 확인한다.

사용법:
    python3 scripts/labs/check-p3.py                          # 키트 fixture
    python3 scripts/labs/check-p3.py data/market/2026-08-10.csv
"""
from __future__ import annotations

import csv
import sys
from collections import Counter
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parents[2]
path = Path(sys.argv[1]) if len(sys.argv) > 1 else KIT_ROOT / "fixtures/project-3/top30-sample.csv"

with path.open(encoding="utf-8-sig", newline="") as fh:
    rows = list(csv.DictReader(fh))
problems: list[str] = []

# 검사 1) 행 수: 상위 30개 계약이다. 실데이터가 부족하면 30 미만도 허용하되 경고한다.
if len(rows) > 30:
    problems.append(f"30개 초과: {len(rows)}행")
elif len(rows) < 30:
    print(f"경고: {len(rows)}행 (30개 미만이면 원인 보고 필요)")

# 검사 2) 정렬: change_percent 내림차순, 동률이면 symbol 오름차순이어야
#          같은 입력에서 항상 같은 순서가 나온다(결정적 정렬).
key = [(-float(r["change_percent"]), r["symbol"]) for r in rows]
if key != sorted(key):
    problems.append("정렬 위반: 상승률 내림차순 + 동률 symbol 오름차순이 아님")

# 검사 3) rank 연속성과 중복 종목 금지.
if [int(r["rank"]) for r in rows] != list(range(1, len(rows) + 1)):
    problems.append("rank가 1부터 연속하지 않음")
dup = [k for k, v in Counter(r["symbol"] for r in rows).items() if v > 1]
if dup:
    problems.append(f"중복 symbol: {dup}")

# 검사 4) 거래대금: 원본 강의 요구값은 거래량이 아니라 거래대금이다.
#          음수·빈값·숫자 아님을 모두 실패로 처리한다.
for r in rows:
    tv = r.get("trading_value_krw", "")
    if not tv.isdigit() or int(tv) < 0:
        problems.append(f"{r['symbol']}: trading_value_krw 오류 {tv!r}")
        break

ties = [(a["rank"], a["symbol"], b["rank"], b["symbol"], a["change_percent"])
        for a, b in zip(rows, rows[1:]) if a["change_percent"] == b["change_percent"]]
print(f"파일: {path}")
print(f"{len(rows)}행, 1위 {rows[0]['company_name']} ({rows[0]['change_percent']}%)")
for t in ties:
    print(f"동률 확인: {t[4]}% → {t[0]}위 {t[1]} / {t[2]}위 {t[3]} (symbol 오름차순)")
if problems:
    print("검증 실패:")
    for p in problems:
        print(f"  - {p}")
    sys.exit(1)
print("검증 통과: 정렬·rank·중복·거래대금 규칙 충족")
