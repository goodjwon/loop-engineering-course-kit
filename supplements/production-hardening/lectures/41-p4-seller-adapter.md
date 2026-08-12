# 41. 판매처 Adapter와 Mock 수집기 만들기

- 구분: 프로젝트 4
- 권장 영상 길이: 20:00
- 시작 멘트: “판매처별 차이를 Adapter 뒤에 숨기고, 네트워크 없이도 재현되는 Mock 수집기로 수집 루프를 완성하겠습니다.”
- 종료 멘트: “두 개의 합성 판매처가 같은 표준 Offer 계약으로 수집되고 오류가 격리됩니다.”

## 학습 목표

- SellerAdapter 인터페이스와 표준 수집 결과를 정의한다.
- MockSellerA·B를 서로 다른 원본 형식으로 구현한다.
- timeout·429·파싱 오류·부분 실패를 테스트한다.

## 시작 상태

- 40강 모델과 fixture importer가 통과해야 한다.
- live source 연결 없이 합성 응답만 사용한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:05 | Adapter의 목적은 모든 판매처를 같은 HTML로 가정하는 것이 아니라 서로 다른 원본을 같은 도메인 계약으로 변환하는 것이다. | SellerAdapter 메서드와 Result 타입을 보여준다. |
| 2:05–4:40 | fetch는 raw response metadata와 status를, parse는 source offer를, normalize는 표준 Observation 후보를 반환하도록 나눈다. | 세 단계와 오류 위치를 그린다. |
| 4:40–7:20 | MockSellerA는 JSON API처럼, MockSellerB는 허용된 feed처럼 다른 fixture 형식을 사용한다. 네트워크 클라이언트는 주입 가능하게 한다. | 두 fixture와 parser를 구현한다. |
| 7:20–10:05 | Adapter 출력에 seller, sourceOfferId, variant hints, 가격 구성 요소, 재고, URL, source timestamp를 포함한다. 누락 필드는 추정하지 않는다. | 정상화 결과를 비교한다. |
| 10:05–12:35 | timeout, 429, 5xx, invalid payload, product not found를 안정적인 오류 코드로 매핑한다. 429는 Retry-After를 존중한다. | 모의 응답별 테스트를 실행한다. |
| 12:35–15:00 | 판매처 A 실패가 B의 성공 관측을 롤백하지 않게 source 단위 트랜잭션과 run summary를 만든다. | partial failure 결과를 확인한다. |
| 15:00–17:25 | 원본 응답은 최소 보존·마스킹 정책을 적용하고 로그에는 토큰, 쿠키, 전체 HTML을 남기지 않는다. | 로그 캡처 테스트를 실행한다. |
| 17:25–20:00 | Adapter contract test suite를 만들어 새 판매처가 같은 규칙을 통과하게 하고, Data Source Register를 갱신한다. | A·B 공통 계약 테스트와 전체 import를 실행한다. |

## Codex 실습 프롬프트

```text
프로젝트 4의 SellerAdapter 계약과 두 Mock Adapter를 구현해라.

인터페이스 단계:
- fetch(sourceRequest) -> raw response metadata
- parse(raw) -> source-specific offers
- normalize(sourceOffer) -> normalized observation candidate
- collect(context) -> source result summary

Mock:
- SellerA: JSON API 형태 fixture
- SellerB: 제휴 feed 형태 fixture

표준 출력:
- sellerId, sourceOfferId, sourceUrl
- product/variant identifiers and hints
- basePrice, shippingFee, unavoidableFee
- conditional discounts
- currency, stockStatus
- sourceObservedAt, fetchedAt

오류 코드:
timeout, rate_limited, upstream_5xx, invalid_payload,
not_found, mapping_review_required, unauthorized

규칙:
- 누락 가격이나 variant를 추정하지 않는다.
- 429 Retry-After 존중, bounded retry
- 판매처별 partial failure 격리
- 비밀·쿠키·전체 응답 로그 금지
- live scraping 구현 금지

공통 Adapter contract tests와 mock network tests를 작성해라.
```

## 수강생 실습 지시

1. SellerA와 SellerB의 서로 다른 fixture를 만든다.
2. 두 Adapter가 같은 normalized schema를 반환하게 한다.
3. 429·timeout·invalid payload를 주입한다.
4. A 실패/B 성공의 partial result를 확인한다.

## Verification Gate

- [ ] Adapter가 source별 파싱과 공통 정규화를 분리한다.
- [ ] Retry-After와 최대 재시도 수가 적용된다.
- [ ] 한 판매처 실패가 다른 성공 관측을 제거하지 않는다.
- [ ] 누락 variant 또는 가격을 임의 추정하지 않는다.
- [ ] 로그에 토큰·쿠키·전체 원문이 없다.

## 자주 발생하는 문제와 복구

- **판매처 조건문이 하나의 거대 수집기에 누적**: source별 Adapter 클래스로 분리하고 contract test만 공유한다.
- **429를 즉시 반복 호출**: Retry-After, jitter, 최대 횟수를 적용하고 스케줄러에 실패 상태를 반환한다.
- **Mock이 실제 구현과 너무 다름**: 네트워크 transport를 주입하고 실제 Adapter도 같은 fetch/parse/normalize 경계를 사용하게 한다.

## 체크포인트

- 권장 커밋: `feat: add seller adapter contract and mocks`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
