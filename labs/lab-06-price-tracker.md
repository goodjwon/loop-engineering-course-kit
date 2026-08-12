# Lab 6. 최저가 검색기 (39–46강)

판매처 4곳(올리브영·마켓컬리·G마켓·11번가) 가격 조사 Agent를 만들고 매일 가격을 갱신하는 Loop를 구성한 뒤, G마켓·11번가 수집 오류를 수정하는 프로젝트다. 46강은 프로젝트 완료가 아니라 연재 진행중 스냅샷의 마지막 항목이다. 모든 판매처 페이지는 합성 HTML fixture이며 로그인·CAPTCHA·차단 우회는 어떤 형태로도 구현하지 않는다.

- fixture: `fixtures/project-4/observations-sample.json`, `fixtures/project-4/<판매처>/*.html`
- 점검 스크립트: `scripts/labs/check-p4.py`

## 점검 스크립트와 기대 출력

아래 명령은 관측 데이터가 39강 계약(final_price 계산식, 조건부 혜택 분리, 품절·실패 제외)을 충족하는지 검사하고 현재 최저가를 계산한다.

```bash
python3 scripts/labs/check-p4.py
```

기대 출력:

```text
variant vitac-1000-60t: 비교 4건 / 제외 1건
  최저가: gmarket G마켓 판매자A(합성) 14,400원 (판매가 11,900 + 배송비 2,500)
  제외: gmarket G마켓 판매자B(합성) 13,400원 (out_of_stock)
검증 통과: 총액 계산·조건부 분리·필수 필드 규칙 충족
```

이 fixture 하나에 프로젝트 4의 함정이 모두 들어 있다.

| 관측 | 판매가 | final_price | 함정 |
|---|---|---|---|
| 올리브영 | 12,900 | 15,400 | — |
| 마켓컬리 | 12,500 | 15,500 | 판매가는 올리브영보다 싸지만 배송비 3,000원 때문에 총액은 더 비싸다 |
| G마켓 판매자A | 11,900 | **14,400** | 정상 재고 중 총액 최저 → 최저가 |
| G마켓 판매자B | 10,900 | 13,400 | 전체 최저이지만 **품절** → 제외 |
| 11번가 | 12,000 | 14,500 | 카드 할인 1,000원은 **조건부** → 총액에 반영 금지 |

`min(판매가)`로 구현하면 판매자B(10,900)가, 카드 할인을 총액에 반영하면 11번가(13,500)가 최저가로 잘못 계산된다. 기대 출력과 다르면 그 지점부터 확인한다.

---

## 39강. 초안 구현

1. products / variants / retailers / observations 데이터 모델과 `final_price = sale_price + shipping_fee + mandatory_fee` 계산 규칙을 만든다.
2. fixture의 관측 5건으로 비교표·가격 이력 화면을 구현한다.
3. 자신의 관측 데이터에 점검 스크립트를 실행한다.

```bash
python3 scripts/labs/check-p4.py data/observations.json
```

- [ ] 화면 최저가가 기대 출력과 같다 (G마켓 판매자A 14,400원).
- [ ] 품절 관측이 목록에서 사라지지 않고 제외 사유와 함께 표시된다.
- [ ] 용량·수량이 다른 상품이 같은 비교에 들어가지 않는다 (variant_key 필수).
- 커밋: `feat: add price tracker prototype`

## 40강. 쿠팡 제거와 올리브영 Agent

1. 데이터소스 목록에서 쿠팡을 비활성화하고 결정 문서에 기록한다. 사유는 "강의 범위·수집 안정성 결정"으로만 적는다 — 확인되지 않은 법적·정책 사유를 단정하지 않는다.
2. `fixtures/project-4/oliveyoung/success.html`을 파싱하는 Agent를 만든다. 기대 추출값: 판매가 12,900 / 배송비 2,500 / 재고 있음.
3. `soldout.html` 파싱 시 stock_status가 `out_of_stock`으로 추출되어야 한다 — 가격이 있어도 품절이다.

- [ ] 추출 결과가 공통 observation 계약을 따른다.
- [ ] 가격 요소를 찾지 못하면 0원이 아니라 `parse_error`로 종료된다.
- 커밋: `feat: add Olive Young price research agent`

## 41강. 마켓컬리 Agent

`marketkurly/success.html` 파싱. 기대 추출값: 판매가 12,500 / 배송비 3,000 / "40,000원 이상 무료"는 `conditional_shipping`으로 분리.

- [ ] 조건부 무료배송이 기본 배송비 0원으로 저장되지 않는다.
- [ ] 올리브영과 같은 contract test suite가 통과한다.
- 커밋: `feat: add Market Kurly price research agent`

## 42강. G마켓 Agent

1. `gmarket/success.html` 파싱. 옵션 목록에 60정(+0원)과 120정(+9,000원)이 있으므로 **target variant를 명시**해야 한다. 60정 기준 기대값: 11,900 + 2,500 = 14,400.
2. 옵션을 지정하지 않으면 `ambiguous_variant`로 실패해야 한다 — 대표가를 특정 옵션 가격으로 오인하는 사고를 차단한다.
3. `failure-missing-price.html`(가격 요소가 제거된 구조 변경 재현)은 `parse_error`로 종료되어야 한다.

- [ ] 120정 선택 시 final_price가 20,900 + 2,500 = 23,400으로 계산된다 (option delta 반영).
- [ ] 가격 누락이 0원으로 저장되지 않는다.
- 커밋: `feat: add Gmarket price research agent`

## 43강. 11번가 Agent

1. `elevenst/success.html` 파싱. 기대값: 즉시 판매가 12,000 / 배송비 2,500 / final 14,500. "카드 결제 시 1,000원 할인"은 conditional_benefits로만 저장한다.
2. `failure-option-load.html`(옵션 JSON 미로드 재현)은 기본 옵션으로 추정하지 말고 실패로 종료한다.
3. 네 판매처를 같은 variant로 비교해 점검 스크립트의 기대 출력이 재현되는지 확인한다.

- [ ] 조건부 카드가가 sale_price로 승격되지 않는다.
- [ ] 네 판매처가 같은 contract test를 통과한다.
- 커밋: `feat: add 11st price research agent`

## 44강. Loop 1 — 일일 가격 갱신

1. fixture 모드로 상품 1개를 첫 실행한다.
2. **같은 run_date로 두 번째 실행**한다 — 기대 결과는 관측 중복 0건이다.
3. 판매처 하나에 429를 주입한다 — 나머지 세 판매처의 정상 관측은 유지되어야 한다(부분 실패 격리).
4. 실행 후 점검 스크립트로 이력·최저가를 검증한다.

- [ ] 판매처별 성공/실패/품절/변경 없음이 보고서에 구분된다.
- [ ] 재시도가 상한과 지연을 갖고 403/429를 우회하지 않는다.
- [ ] 실패가 0원이나 품절로 변환되지 않는다.
- 커밋: `feat: automate daily retailer price updates`

## 45강. G마켓 수집 오류 수정

repair loop의 표준 절차를 그대로 밟는다.

```bash
# 1) 실패 재현: 수정 전에 실패 fixture로 단일 테스트가 실패하는 것을 먼저 확인한다
python3 -m pytest tests/test_gmarket_parser.py -k missing_price   # (테스트 구성에 맞게 조정)
# 2) 원인 분류: selector missing / option model change / price format change 중 하나로 기록
# 3) 최소 수정 후 G마켓 fixture 전체 회귀
python3 -m pytest tests/test_gmarket_parser.py
# 4) 공통 contract test와 Loop 재실행으로 다른 판매처 영향 없음을 확인
```

- [ ] 수정 전 실패가 fixture에서 재현되었다 (재현 없는 수정 금지).
- [ ] 임의 숫자를 가격으로 fallback하지 않았다.
- [ ] Memory에는 일반화된 재발 방지 규칙만 저장했다 (당일 수치 저장 금지).
- 커밋: `fix: repair Gmarket price parsing regression`

## 46강. 11번가 수집 오류 수정과 연재 상태 기록

1. `elevenst/failure-option-load.html`로 실패를 재현하고 45강과 같은 절차로 수정한다.
2. 금지 사항을 확인한다: 이전 가격을 새 observed_at으로 복사하지 않는다(오래된 값은 stale로 명시), 조건부 혜택을 sale_price로 저장하지 않는다.
3. `docs/progress.md`에 "연재 진행중" 상태와 남은 과제를 기록한다 — 최종 완료로 표현하지 않는다.

- [ ] 네 판매처 공통 contract test가 통과한다.
- [ ] 점검 스크립트 기대 출력이 유지된다 (회귀 확인).
- 커밋: `fix: repair 11st price collection regression`

## 복구

- **최저가가 13,400원(품절 판매자)으로 계산됨**: stock_status 필터가 비교 로직에 없다. UI 필터가 아니라 도메인 계산에서 제외한다.
- **최저가가 13,500원(카드 할인 반영)으로 계산됨**: 조건부 혜택이 final_price에 섞였다. conditional_benefits로 분리한다.
- **배송비 누락이 0원 처리됨**: 필수 구성 요소 누락은 관측 실패로 종료한다. 무료배송은 명시적 0원만 인정한다.
- **구조 변경 후 0원이 저장됨**: parse_error 종료가 빠졌다. `failure-missing-price.html` 테스트를 기준으로 삼는다.
