#!/usr/bin/env python3
"""프로젝트 4(최저가 검색기) 관측 데이터 점검·최저가 계산 스크립트.

관측 JSON이 39강 계약(final_price = sale + shipping + mandatory, 조건부 혜택 분리,
품절·수집 실패 제외)을 충족하는지 확인하고 variant별 현재 최저가를 출력한다.

사용법:
    python3 scripts/labs/check-p4.py                          # 키트 fixture
    python3 scripts/labs/check-p4.py data/observations.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parents[2]
path = Path(sys.argv[1]) if len(sys.argv) > 1 else KIT_ROOT / "fixtures/project-4/observations-sample.json"

obs = json.loads(path.read_text(encoding="utf-8"))["observations"]
problems: list[str] = []

for o in obs:
    label = f"{o['retailer']}/{o['seller_name']}"
    # 검사 1) 총액 계산: 최저가는 표시가가 아니라 final_price로 비교한다.
    expected = o["sale_price"] + o["shipping_fee"] + o["mandatory_fee"]
    if o["final_price"] != expected:
        problems.append(f"{label}: final_price {o['final_price']} ≠ {expected}")
    # 검사 2) 조건부 혜택 분리: 쿠폰·카드 할인이 final_price에 이미 빠져 있으면 안 된다.
    #          (조건부 금액은 conditional_benefits 배열에만 존재해야 한다)
    for b in o.get("conditional_benefits", []):
        if b.get("amount") and o["final_price"] < expected:
            problems.append(f"{label}: 조건부 할인이 final_price에 반영됨")
    # 검사 3) 필수 필드: 출처 URL·관측시각(timezone 포함)이 없으면 비교에 쓸 수 없다.
    if not o.get("product_url") or "+" not in o.get("observed_at", ""):
        problems.append(f"{label}: product_url 또는 observed_at(timezone) 누락")

# 최저가 계산: 수집 성공 + 재고 있음 관측만 비교 대상이다.
by_variant: dict[str, list[dict]] = {}
for o in obs:
    by_variant.setdefault(o["variant_key"], []).append(o)

print(f"파일: {path} (관측 {len(obs)}건)")
for variant, group in by_variant.items():
    ok = [o for o in group if o["collection_status"] == "success" and o["stock_status"] == "in_stock"]
    skipped = [o for o in group if o not in ok]
    best = min(o["final_price"] for o in ok)
    winners = [o for o in ok if o["final_price"] == best]
    tag = "공동 최저가" if len(winners) > 1 else "최저가"
    print(f"variant {variant}: 비교 {len(ok)}건 / 제외 {len(skipped)}건")
    for w in winners:
        print(f"  {tag}: {w['retailer']} {w['seller_name']} {best:,}원"
              f" (판매가 {w['sale_price']:,} + 배송비 {w['shipping_fee']:,})")
    for s in skipped:
        reason = s["stock_status"] if s["collection_status"] == "success" else s["collection_status"]
        print(f"  제외: {s['retailer']} {s['seller_name']} {s['final_price']:,}원 ({reason})")

if problems:
    print("검증 실패:")
    for p in problems:
        print(f"  - {p}")
    sys.exit(1)
print("검증 통과: 총액 계산·조건부 분리·필수 필드 규칙 충족")
