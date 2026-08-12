#!/usr/bin/env python3
"""프로젝트 2(스타트업랭크) fixture 점검·순위 계산 스크립트.

companies.json과 revenues.json을 20강 데이터 계약으로 검증한 뒤,
같은 period·metric(revenue)·currency 안에서만 매출 순위를 계산해 출력한다.

사용법:
    python3 scripts/labs/check-p2.py                          # 키트 fixture
    python3 scripts/labs/check-p2.py data/companies.json data/revenues.json
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parents[2]
if len(sys.argv) > 2:
    companies_path, revenues_path = Path(sys.argv[1]), Path(sys.argv[2])
else:
    companies_path = KIT_ROOT / "fixtures/project-2/companies.json"
    revenues_path = KIT_ROOT / "fixtures/project-2/revenues.json"

companies = json.loads(companies_path.read_text(encoding="utf-8"))["items"]
revenues = json.loads(revenues_path.read_text(encoding="utf-8"))["items"]
problems: list[str] = []

# 검사 1) 회사 ID 중복: 같은 회사가 두 번 등재되면 Loop 1 멱등성이 깨진 것이다.
dup = [k for k, v in Counter(c["company_id"] for c in companies).items() if v > 1]
if dup:
    problems.append(f"중복 company_id: {dup}")

# 검사 2) 참조 무결성: 매출 레코드가 존재하지 않는 회사를 가리키면 안 된다.
known = {c["company_id"] for c in companies}
for r in revenues:
    if r["company_id"] not in known:
        problems.append(f"revenues: 존재하지 않는 회사 {r['company_id']}")

# 검사 3) 금액 규칙: 음수 금액 금지. 공개 수치가 없으면 amount=null(not_found)로 둔다.
for r in revenues:
    if r["amount"] is not None and r["amount"] < 0:
        problems.append(f"{r['company_id']}: 음수 금액 {r['amount']}")

# 순위 계산: metric=revenue이고 amount와 출처 URL이 있는 레코드만 대상으로 한다.
#   - metric=gross_transaction_value(거래액)는 매출이 아니므로 제외한다.
#   - amount=null(not_found)은 순위에 넣지 않는다.
period, currency = "2025", "KRW"
ranked = [r for r in revenues
          if r["metric"] == "revenue" and r["amount"] is not None
          and r["source_url"] and r["period"] == period and r["currency"] == currency]
ranked.sort(key=lambda r: -r["amount"])
excluded = len(revenues) - len(ranked)

name = {c["company_id"]: f"{c['company_name']}({c['service_name']})" for c in companies}
print(f"기준: period={period}, metric=revenue, currency={currency}")
print(f"순위 대상 {len(ranked)}건 / 제외 {excluded}건 (거래액·not_found 등)")
rank, prev = 0, None
for idx, r in enumerate(ranked, 1):
    if r["amount"] != prev:      # 동률이면 이전 순위를 유지한다 (competition ranking)
        rank, prev = idx, r["amount"]
    print(f"  {rank}위 {name[r['company_id']]} {r['amount']:,}원 [{r['source_type']}]")

if problems:
    print("검증 실패:")
    for p in problems:
        print(f"  - {p}")
    sys.exit(1)
print("검증 통과: ID·참조·금액 규칙 충족")
