# Lab 5. 특징주 분석기 (31–38강)

매일 상승률 상위 30개 종목을 선정하고(Loop 1), 종목별 관련 뉴스를 조사해 호재 후보와 테마 Top 3를 리포트로 만든 뒤(Loop 2), 뉴스 범위를 당일에서 최근 7일로 확장하는 프로젝트다. 모든 데이터는 합성이며 산출물은 투자 조언이 아니다.

- fixture: `fixtures/project-3/top30-sample.csv` — 상승률 내림차순 30행
- 점검 스크립트: `scripts/labs/check-p3.py`

## 점검 스크립트와 기대 출력

아래 명령은 Loop 1 출력이 33강 계약(정렬·rank 연속·중복 금지·거래대금 필수·동률 tie-break)을 충족하는지 검사한다.

```bash
python3 scripts/labs/check-p3.py
```

기대 출력:

```text
30행, 1위 새롬바이오 (29.98%)
동률 확인: 23.10% → 7위 A1007 / 8위 A1008 (symbol 오름차순)
검증 통과: 정렬·rank·중복·거래대금 규칙 충족
```

읽는 방법:

- **동률 확인** 줄이 핵심이다. 7위와 8위는 등락률이 같으므로(23.10%) symbol 오름차순으로 순서가 결정된다. 재실행할 때마다 순서가 바뀌면 결정적 정렬이 빠진 것이다.
- fixture의 열 이름은 `trading_value_krw`(거래대금)다. 거래량(volume)을 저장하면 검사 4에서 실패한다 — 원본 강의의 요구값은 거래대금이다.

---

## 31강. 프로젝트 설명과 Preview

리포트 필드 목록과 두 Loop의 책임 분리를 문서화한다.

| 구성 요소 | 담당 | 산출물 |
|---|---|---|
| Loop 1 | 시장 수치 | 상위 30개 + 등락률 + 거래대금 |
| Sub Agent (뉴스 조사) | 기사 후보 | evidence_id가 붙은 관련 기사 |
| Loop 2 | 분석·리포트 | 호재 후보, 테마 Top 3, 일일 리포트 |

금지·허용 문장 쌍을 작성한다. 예시:

| 금지 | 허용 |
|---|---|
| "공시 때문에 급등" | "당일 08:30 공급계약 공시 접수 (인과 미확인)" |
| "매수 추천 / 목표가 15,000원" | (대체 불가 — 리포트에 존재하면 안 되는 표현) |

- 커밋: `docs: define featured stock analyzer workflow`

## 32강. 초안 구현

1. `data/market/YYYY-MM-DD.csv`(시장 수치)와 `data/evidence/YYYY-MM-DD.json`(기사 근거)을 분리한 구조를 만든다. fixture를 `data/market/2026-08-10.csv`로 복사해 입력으로 사용한다.
2. `reports/2026-08-10/report.md`를 렌더링한다 — 순위표, 종목별 근거 카드, 테마 Top 3 자리, 투자 조언 아님 고지.
3. 오류 fixture 3종으로 verifier 실패를 확인한다: 근거 없는 claim / 거래일 이후 기사 / "매수" 표현.

- [ ] 모든 분석 claim에 evidence_id 또는 "근거 없음" 상태가 있다.
- [ ] 같은 거래일 재실행이 리포트를 중복 생성하지 않는다.
- 커밋: `feat: add featured stock report prototype`

## 33강. Loop 1 — 상위 30개 선정

1. fixture를 입력으로 Loop 1을 구현한다. 출력 필드: trade_date, market, rank, symbol, company_name, change_percent, trading_value, currency, observed_at, source.
2. 자신의 출력에 점검 스크립트를 실행한다.

```bash
python3 scripts/labs/check-p3.py data/market/2026-08-10.csv
```

3. 경계 사례를 검증한다: 중복 symbol 주입 → 실패, 거래대금 삭제 → 실패, 29행 입력 → 경고와 함께 정상 종료.

- [ ] 기대 출력의 동률 확인 줄이 그대로 재현된다.
- [ ] 휴장일 입력이 빈 리포트가 아니라 `no_trading_day` 상태로 종료된다.
- 커밋: `feat: collect daily top 30 market movers`

## 34강. Sub Agent 1 — 뉴스 조사 (1/2)

1. 종목별 검색 쿼리 규칙(회사명 + 종목코드 + 별칭)과 evidence 스키마를 만든다.
2. 종목 3개 리허설에서 포함·제외 이유를 확인한다. 이 단계는 **기사 후보 수집까지만**이며 호재 판단은 다음 강의다.

제외 규칙 확인표:

| 사례 | 기대 판정 |
|---|---|
| 동명이인·다른 법인 기사 | irrelevant 제외 |
| 같은 원문의 재배포 기사 | duplicate_of 표시 |
| 거래일 이후 게시 기사 | future_evidence 제외 |
| 추적 파라미터만 다른 URL | canonical 정규화 후 중복 처리 |

- 커밋: `feat: add stock news discovery subagent`

## 35강. Sub Agent 1 (2/2) — 호재 후보와 테마 Top 3

1. confirmed_facts(기사로 확인된 사실)와 catalyst_candidates(해석 후보)를 분리한 출력을 만든다.
2. 테마 집계 규칙을 구현한다: 고유 종목 수 → 근거 수 → 테마 이름 순의 결정적 정렬, 근거 있는 테마만 최대 3개.
3. 왜곡 테스트: 한 종목의 기사 10건을 복제해도 그 테마의 고유 종목 수가 1이면 Top 3를 지배하지 못해야 한다.

- [ ] 재배포 기사가 한 근거로만 집계된다.
- [ ] 테마가 2개뿐이면 Top 3를 억지로 채우지 않는다.
- 커밋: `feat: add evidence-bound catalyst and theme analysis`

## 36강. Loop 2 — 일일 뉴스·테마 리포트

1. 종목 5개로 dry-run 후 30개로 확장한다.
2. 부분 실패 정책을 확인한다: 한 종목의 뉴스 수집 실패 시 해당 종목을 누락 사유와 함께 표시하고 나머지는 진행한다.
3. verifier 통과 결과만 `reports/published/`에 반영한다. 검증 실패 시 published가 갱신되지 않아야 한다.

- [ ] 입력 30종목과 리포트 종목 수의 차이가 사유와 함께 설명된다.
- [ ] 같은 거래일 재실행이 멱등적이다.
- 커밋: `feat: automate daily stock news and theme report`

## 37강. 7일 확장 (1/2)

날짜 계약을 코드보다 먼저 고정한다: timezone Asia/Seoul, 시작 `trade_date - 6일 00:00:00`, 끝 `trade_date 23:59:59`. 아래 스크립트로 경계를 직접 확인한다.

```bash
python3 - <<'EOF'
# 7일 창 경계 확인: trade_date=2026-08-10이면 8/4~8/10이 대상이다 (7개 달력일)
from datetime import date, timedelta
trade_date = date(2026, 8, 10)
start = trade_date - timedelta(days=6)
days = [(start + timedelta(days=i)).isoformat() for i in range(7)]
print("수집 대상:", days)
assert days[0] == "2026-08-04" and days[-1] == "2026-08-10" and len(days) == 7
print("경계 확인 통과: 8/3 기사는 제외, 8/4 00:00 기사부터 포함")
EOF
```

evidence에 `days_before_trade`, `window_role(same_day | recent_context)` 필드를 추가하고, 과거 기사에는 인과 확정 표현을 낮추는 규칙을 넣는다.

- [ ] 8일치(8/3 포함)가 수집되면 시작일 계산 오류다.
- [ ] 정책 변경 전후의 근거 수 변화가 표로 비교된다.
- 커밋: `feat: expand stock news window to seven days`

## 38강. 7일 확장 (2/2) — 회귀 검증

1. 날짜 경계·중복 제거·recent_context 표시를 회귀 검증한다. 중복 제거는 7일 전체 범위에 적용되어야 한다 (같은 기사가 날짜별로 여러 번 잡히는 문제).
2. 테마 Top 3 회귀: 오래된 기사 하나가 테마를 왜곡하지 않는지 전후 집계를 비교한다.
3. 통과 후 Automation 설정과 Memory(재사용 규칙만)를 갱신한다.

- [ ] 당일 모드의 기존 정상 사례가 그대로 유지된다.
- [ ] published 결과가 전체 검증 후에만 바뀐다.
- 커밋: `fix: verify seven-day news collection policy`

## 복구

- **재실행마다 순위 순서가 다름**: 동률 tie-breaker(symbol 오름차순)가 없다. check-p3.py 검사 2가 기준이다.
- **거래량을 저장함**: 원본 요구값은 거래대금이다. 데이터 계약에 두 필드를 분리한다.
- **날짜가 하루 밀림**: UTC 변환 시점의 문제다. 거래일과 기사 시각의 timezone을 명시한다.
- **기사 제목만으로 원인을 확정함**: catalyst_candidates로 격하하고 불확실성 문구를 강제한다.
