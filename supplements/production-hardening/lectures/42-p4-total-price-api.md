# 42. 총비용 정규화와 최저가 비교 API

- 구분: 프로젝트 4
- 권장 영상 길이: 18:00
- 시작 멘트: “조건이 다른 가격을 억지로 하나로 만들지 않고, 비교 가능한 총비용과 제외 사유를 함께 반환하겠습니다.”
- 종료 멘트: “같은 variant·통화·배송 조건 안에서만 최저가가 계산되고 조건부 혜택은 별도로 보입니다.”

## 학습 목표

- ComparablePrice 계산 규칙을 순수 함수로 구현한다.
- 현재 offer·가격 이력·비교 API를 만든다.
- 비교 불가 사유와 stale 상태를 응답에 포함한다.

## 시작 상태

- 40강 가격 이력과 41강 두 판매처 관측이 DB에 있어야 한다.
- 39강 총비용 정의와 기본 배송 지역을 확인한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:00 | 최저가는 단순 min(basePrice)가 아니다. 같은 variant, 통화, 배송 지역, 재고 조건을 통과한 offer의 필수 총비용에서 결정한다. | 세 offer의 비교 예시를 계산한다. |
| 2:00–4:30 | ComparablePrice는 base + shipping + unavoidable fee다. 조건부 할인은 별도 배열이며 기본값에 빼지 않는다. | 순수 함수와 결과 타입을 작성한다. |
| 4:30–7:00 | 품절, 가격 누락, 통화 불일치, variant review 필요, 관측 만료는 excludedReason으로 반환한다. 조용히 목록에서 사라지게 하지 않는다. | 포함·제외 표를 만든다. |
| 7:00–9:35 | GET product detail은 variant와 현재 offer를, compare API는 정렬된 comparable offers를, history API는 판매처별 관측을 반환한다. | 세 API 계약을 구현한다. |
| 9:35–12:00 | stale threshold를 source 설정으로 두고 관측 시각과 데이터 기준시각을 meta에 표시한다. stale offer가 자동으로 “최저가” 배지를 받지 않게 한다. | 오래된 fixture 테스트를 실행한다. |
| 12:00–14:15 | 동률 total은 공동 최저가로 표시하고 보조 정렬은 판매처명 등 안정성만 담당한다. | 동률 테스트를 추가한다. |
| 14:15–16:15 | 잘못된 variant, 다른 통화, 음수 비용, overflow, 범위 밖 배송지를 계약 테스트한다. | 4xx 오류와 excludedReason을 확인한다. |
| 16:15–18:00 | API 테스트와 독립 계산 Verification Agent를 실행해 DB 관측으로 최저가를 재계산한다. | OpenAPI와 검증 리포트를 저장한다. |

## Codex 실습 프롬프트

```text
프로젝트 4의 가격 비교 도메인 로직과 API를 구현해라.

ComparablePrice:
basePriceMinor + shippingFeeMinor + unavoidableFeeMinor

기본 계산에서 제외:
- coupon
- membership price
- card discount
- first-purchase discount
이들은 조건부 혜택으로 별도 표시한다.

비교 포함 조건:
- 같은 variantKey
- 같은 currency
- 지원 배송 지역
- in_stock
- 유효한 최신 observation
- reviewRequired=false

제외 사유를 반환:
out_of_stock, stale, different_currency, different_variant,
missing_component, unsupported_region, review_required

API:
- GET /api/products/{productId}
- GET /api/variants/{variantId}/offers?region=
- GET /api/variants/{variantId}/history?from=&to=&sellerId=

동률 공동 최저가, source observedAt, fetchedAt, stale status, conditional discounts를 보존해라.
순수 함수 테스트와 원시 DB에서 재계산하는 Verification 테스트를 작성해라.
```

## 수강생 실습 지시

1. 총비용 계산 예제 다섯 개를 테스트한다.
2. 품절·stale·통화 불일치 offer의 제외 사유를 확인한다.
3. 동률 최저가와 조건부 할인 표시 데이터를 확인한다.
4. 세 API를 OpenAPI 또는 curl로 호출한다.

## Verification Gate

- [ ] 조건부 할인이 기본 comparableTotal에서 빠진다.
- [ ] 서로 다른 variant·currency가 같은 최저가에 섞이지 않는다.
- [ ] stale offer가 최신 최저가로 표시되지 않는다.
- [ ] 제외된 offer에 명시적 reason이 있다.
- [ ] 최저가 결과를 원시 관측에서 독립 재계산할 수 있다.

## 자주 발생하는 문제와 복구

- **배송비 null을 0으로 간주**: missing_component로 제외하고 무료배송은 명시적 0만 허용한다.
- **품절 최저가가 1위**: stockStatus 필터를 도메인 함수에 넣고 UI 필터에만 의존하지 않는다.
- **쿠폰가를 기본 최저가로 표시**: 조건부 가격 배지를 분리하고 적용 조건을 사용자에게 보여준다.

## 체크포인트

- 권장 커밋: `feat: add comparable total price APIs`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
