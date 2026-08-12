#!/usr/bin/env python3
"""프로젝트 1 fixture 점검 스크립트.

fixtures/project-1/disclosures.json이 강의 기준을 충족하는지 확인한다.
수강생 실습 저장소에서는 data/disclosures.json을 검사하도록 경로 인자를 지원한다.

사용법:
    python3 scripts/labs/check-p1.py                 # 키트 fixture 점검
    python3 scripts/labs/check-p1.py data/disclosures.json  # 실습 저장소 데이터 점검
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parents[2]
path = Path(sys.argv[1]) if len(sys.argv) > 1 else KIT_ROOT / "fixtures/project-1/disclosures.json"

data = json.loads(path.read_text(encoding="utf-8"))
items = data["items"]
problems: list[str] = []

# 검사 1) 고유 ID: 같은 공시가 두 번 추가되면 Automation 멱등성이 깨진 것이다.
ids = [it["id"] for it in items]
dup = [k for k, v in Counter(ids).items() if v > 1]
if dup:
    problems.append(f"중복 ID: {dup}")

# 검사 2) 날짜 형식: eventDate가 YYYY-MM-DD로 파싱되어야 캘린더 배치가 가능하다.
for it in items:
    try:
        date.fromisoformat(it["eventDate"])
    except ValueError:
        problems.append(f"{it['id']}: eventDate 형식 오류 {it['eventDate']!r}")

# 검사 3) 상태 규칙: filed는 원문 URL이 필수이고, expected는 filedAt이 없어야 한다.
for it in items:
    if it["status"] == "filed" and not it.get("sourceUrl"):
        problems.append(f"{it['id']}: filed인데 sourceUrl 누락")
    if it["status"] == "expected" and it.get("filedAt"):
        problems.append(f"{it['id']}: expected인데 filedAt 존재")

# 검사 4) 수집시각: fetchedAt에 timezone(+09:00 또는 Z)이 있어야 한다.
for it in items:
    fetched = it.get("fetchedAt") or ""
    if not (fetched.endswith("Z") or "+" in fetched):
        problems.append(f"{it['id']}: fetchedAt timezone 누락")

by_status = Counter(it["status"] for it in items)
print(f"파일: {path}")
print(f"공시 수: {len(items)}건 (filed {by_status['filed']} / expected {by_status['expected']})")
if problems:
    print("검증 실패:")
    for p in problems:
        print(f"  - {p}")
    sys.exit(1)
print("검증 통과: 중복 없음, 날짜·상태·출처·timezone 규칙 충족")
