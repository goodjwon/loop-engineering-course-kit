# 40. 상품·판매처·가격이력 데이터 모델 구현

- 구분: 프로젝트 4
- 권장 영상 길이: 18:00
- 시작 멘트: “상품 이름 문자열 하나가 아니라 동일성·판매처·관측 시각을 보존하는 가격 이력 모델을 구현하겠습니다.”
- 종료 멘트: “같은 상품 variant의 여러 판매처 가격이 중복 없이 시간순으로 저장됩니다.”

## 학습 목표

- Product·Variant·Seller·Offer·PriceObservation 모델을 구현한다.
- 통화와 금액을 정수 최소 단위로 저장한다.
- 관측 이벤트의 idempotency와 이력 보존 규칙을 만든다.

## 시작 상태

- 39강 PRD와 `fixtures/products.json`을 준비한다.
- 프로젝트 공통 FastAPI·SQLite 골격을 재사용한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:00 | 현재 가격과 가격 이력은 다른 개념이다. 원본 관측을 append하고 현재값은 최신 유효 관측에서 계산한다. | ERD와 current offer view를 그린다. |
| 2:00–4:35 | Product는 공통 상품, Variant는 비교 단위, Seller는 판매처, Offer는 판매 페이지, Observation은 시점별 값이다. | fixture JSON을 다섯 모델로 매핑한다. |
| 4:35–7:10 | 금액은 통화별 최소 단위 정수로 저장한다. currency가 다르면 같은 최저가 계산에서 제외한다. | float 오차 예시와 integer schema를 비교한다. |
| 7:10–9:45 | 가격 구성 요소와 stockStatus, sourceUrl, observedAt, fetchedAt, adapterVersion을 Observation에 둔다. | SQLite migration을 작성한다. |
| 9:45–12:20 | 동일 관측 재실행을 막는 idempotency key를 offerId, observedAt, normalized payload hash로 설계한다. 실제 변화가 없더라도 heartbeat 저장 정책을 결정한다. | 같은 fixture 두 번 import를 실행한다. |
| 12:20–14:50 | 상품명으로 variant를 자동 합치지 않는다. 불확실한 매칭은 candidate와 reviewRequired로 남긴다. | 모호한 모델명 fixture를 거부한다. |
| 14:50–16:25 | foreign key, unique index, latest query index와 삭제 정책을 추가한다. 원본 출처 추적은 유지한다. | migration과 query plan을 확인한다. |
| 16:25–18:00 | model tests와 fixture import 테스트를 통과시키고 DB 샘플을 조회한다. | 두 판매처의 시간순 이력을 보여준다. |

## Codex 실습 프롬프트

```text
프로젝트 4의 SQLite 데이터 모델과 fixture import를 구현해라.

엔터티:
- Product
- Variant
- Seller
- Offer
- PriceObservation

PriceObservation 필수 필드:
- observationId
- offerId
- basePriceMinor
- shippingFeeMinor
- unavoidableFeeMinor
- conditionalDiscounts[] 또는 별도 테이블
- currency
- stockStatus
- observedAt with timezone
- fetchedAt
- sourceUrl
- adapterVersion
- payloadHash

규칙:
- 금액은 float가 아닌 최소 단위 정수
- current price는 최신 유효 observation으로 계산
- 원본 이력은 append-only가 기본
- 동일 입력 재실행 idempotent
- 서로 다른 currency와 variant를 자동 병합하지 않는다.
- 불확실한 variant 매칭은 reviewRequired

migration, repository, fixture importer, duplicate/ambiguous/timezone 테스트를 만들어라.
```

## 수강생 실습 지시

1. ERD와 각 엔터티 책임을 문서화한다.
2. fixture를 SQLite에 두 번 import한다.
3. 모호한 variant와 timezone 없는 관측을 오류 fixture로 추가한다.
4. 최신 관측과 전체 이력을 각각 조회한다.

## Verification Gate

- [ ] 가격이 부동소수점으로 저장되지 않는다.
- [ ] 같은 fixture 재실행이 관측을 중복 생성하지 않는다.
- [ ] 상품명 유사도만으로 variant가 합쳐지지 않는다.
- [ ] 모든 관측에 sourceUrl과 timezone 시각이 있다.
- [ ] 현재값 계산이 이력을 삭제하거나 덮어쓰지 않는다.

## 자주 발생하는 문제와 복구

- **현재가 열 하나만 갱신**: Observation append와 current view를 분리한다.
- **payloadHash만으로 전역 중복 처리**: offer와 관측 시각 범위를 포함해 다른 판매처의 같은 가격을 보존한다.
- **variant 식별자가 판매처마다 다름**: 내부 variantKey와 source-specific identifier 매핑을 별도 테이블로 둔다.

## 체크포인트

- 권장 커밋: `feat: add product and price history data model`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
