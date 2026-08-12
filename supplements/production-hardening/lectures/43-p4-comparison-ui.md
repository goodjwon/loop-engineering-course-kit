# 43. 판매처 비교 UI와 가격이력 차트

- 구분: 프로젝트 4
- 권장 영상 길이: 18:00
- 시작 멘트: “사용자가 가격 숫자뿐 아니라 구성 요소·출처·신선도·변동 이력을 함께 판단할 수 있는 화면을 만들겠습니다.”
- 종료 멘트: “같은 variant의 판매처별 총비용과 시간별 가격 변화가 접근 가능한 UI로 표시됩니다.”

## 학습 목표

- 상품·variant 선택과 비교표를 구현한다.
- 가격 구성 요소와 조건부 혜택·stale·제외 사유를 표현한다.
- 가격 이력 차트와 표 대안을 제공한다.

## 시작 상태

- 42강 API와 25강에서 만든 공통 UI 상태 패턴을 사용할 수 있다.
- 상품 fixture의 variant가 최소 두 개 있어야 한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:05 | 완성 화면에서 variant 선택을 먼저 고정하고, 판매처 순위를 comparable total 기준으로 보여준다. | 다른 용량을 선택했을 때 목록이 완전히 바뀌는 장면을 보여준다. |
| 2:05–4:30 | UI Agent가 product header, variant selector, offer table, price breakdown, history, source meta의 컴포넌트 경계를 제안한다. | 읽기 전용 설계 리뷰를 승인한다. |
| 4:30–7:05 | 비교표에 총비용, 상품가, 배송비, 필수 수수료, 재고, 관측시각, 판매처 링크를 표시한다. 공동 최저가를 처리한다. | 두 판매처 정상 데이터를 렌더링한다. |
| 7:05–9:35 | 조건부 할인은 “적용 가능성 확인 필요”로 분리하고 조건을 노출한다. stale·품절·비교 제외 offer도 별도 섹션에 이유와 함께 표시한다. | 쿠폰과 stale fixture를 확인한다. |
| 9:35–12:05 | 가격 이력 차트는 seller별 series, 통화 단위, 날짜 범위, 빈 구간을 보존한다. 누락 날짜를 0으로 채우지 않는다. | 차트와 데이터 표를 함께 만든다. |
| 12:05–14:20 | URL에 product, variant, 기간, seller 필터를 저장해 새로고침·공유가 가능하게 한다. 오래된 URL의 잘못된 variant는 안전한 오류로 처리한다. | URL 복사와 복원을 시연한다. |
| 14:20–16:05 | loading, refresh, empty, partial source failure, error 상태를 구현하고 이전 정상 데이터를 무조건 지우지 않는다. | SellerA 오류 상태를 재현한다. |
| 16:05–18:00 | 키보드 탐색, 표 header, 차트 대체 텍스트, 좁은 화면, URL 상태 테스트와 build를 실행한다. | 접근성·UI 테스트 결과를 기록한다. |

## Codex 실습 프롬프트

```text
프로젝트 4의 가격 비교 UI를 구현해라.

필수 영역:
- product summary
- explicit variant selector
- source freshness/data as-of
- comparable offers table
- price component breakdown
- conditional discount section
- excluded/stale/out-of-stock offers with reasons
- price history chart plus accessible data table
- source partial failure notice

표 정렬 기준은 API comparableTotal을 사용하고 UI에서 재계산하지 마라.
URL state:
- productId
- variantId
- from/to
- selected sellerIds

상태:
loading, refreshing, success, empty, partial failure, error

누락 기간을 0으로 만들지 말고, 서로 다른 currency/variant를 한 차트에 합치지 마라.
UI·접근성 Sub Agent 리뷰, component tests, URL restoration test, production build를 수행해라.
```

## 수강생 실습 지시

1. variant 두 개와 판매처 두 곳을 전환한다.
2. 조건부 혜택과 제외 사유가 보이는 fixture를 렌더링한다.
3. 가격 이력 차트와 대체 표를 구현한다.
4. 공유 URL을 새 탭에서 복원한다.

## Verification Gate

- [ ] variant 선택이 명시적이며 다른 variant가 섞이지 않는다.
- [ ] 표시 총비용 구성 요소와 관측시각을 볼 수 있다.
- [ ] 조건부 할인과 필수 비용이 시각적으로 구분된다.
- [ ] 차트의 정보가 접근 가능한 표로도 제공된다.
- [ ] partial failure가 전체 화면의 정상 데이터까지 숨기지 않는다.

## 자주 발생하는 문제와 복구

- **UI에서 배송비를 다시 합산**: API의 comparableTotal과 breakdown만 표시해 계산 진실 원천을 하나로 유지한다.
- **차트가 서로 다른 통화를 겹침**: currency별 분리 또는 비교 거부 규칙을 적용한다.
- **판매처 링크가 추적 불가**: sourceUrl을 offer 데이터에서 가져오고 rel 속성과 새 창 안내를 적용한다.

## 체크포인트

- 권장 커밋: `feat: build price comparison and history UI`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
