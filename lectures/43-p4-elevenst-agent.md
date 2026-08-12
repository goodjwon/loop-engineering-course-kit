# 43. Sub Agent 4 - 11번가 가격조사 에이전트 만들기

- 구분: 프로젝트 4 · 최저가 검색기
- 원본 재생시간: 20:28
- 원 과정 게시일/마지막 업데이트일: 2026-08-10
- 시작 멘트: “네 번째 판매처인 11번가 Agent를 만들고 옵션·배송·프로모션 정보를 공통 계약에 맞추겠습니다.”
- 종료 멘트: “11번가 전용 파서와 Agent가 추가되어 네 판매처를 동일 variant·final_price 기준으로 비교할 수 있게 되었습니다.”

## 학습 목표

- 11번가 fixture의 상품·옵션·판매자·배송 정보를 추출한다.
- 즉시할인과 조건부 할인, 옵션 추가금을 구분한다.
- 네 판매처 공통 contract test와 비교 결과를 확인한다.

## 시작 상태

- 11번가 성공·옵션 가격·품절·구조 변경 fixture를 준비한다.
- G마켓 중간 모델을 복사하지 않고 공통 패턴만 재사용한다.
- target variant를 고정한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:52 | 11번가의 표시 가격 요소와 옵션 선택 구조를 mapping한다. | fixture에서 필드를 표시한다. |
| 2:52–6:58 | elevenst-price-researcher 설정과 중간 모델을 작성한다. | Agent TOML과 parser 구조를 만든다. |
| 6:58–12:05 | 즉시 할인, 옵션 추가금, 배송비, 조건부 혜택을 계산한다. | final_price 구성요소를 출력한다. |
| 12:05–17:12 | 성공·품절·옵션 누락·구조 변경 fixture를 검증한다. | contract test를 실행한다. |
| 17:12–20:28 | 네 판매처 결과를 동일 variant 기준으로 비교한다. | 현재 최저가와 관측시각을 확인한다. |

## 핵심 설계 메모

- 즉시 적용 판매가와 특정 결제수단 혜택을 분리한다.
- 옵션 목록 로딩 실패를 기본 옵션으로 추정하지 않는다.
- 판매자·배송 정보가 다른 오퍼는 별도 observation으로 저장한다.

## Codex 실습 프롬프트

```text
elevenst-price-researcher Sub Agent와 fixture parser를 구현해라.

추출:
- listing_id, seller_name, product_name
- target option path와 variant_key
- list_price, immediate_sale_price, option_delta
- shipping_fee, shipping_condition
- conditional card/member/coupon benefits
- stock_status, observed_at

규칙:
- 즉시 적용 가격만 sale_price에 반영
- 조건부 혜택은 별도 필드
- 옵션 로딩 실패를 기본값으로 추정하지 않음
- 판매자별 오퍼 분리
- 성공/품절/옵션누락/구조변경 fixture test
- 실제 사이트 우회 동작 금지

공통 contract test와 네 판매처 비교 검증을 실행해라.
```

## 수강생 실습 지시

1. 11번가 mapping 표를 작성한다.
2. Agent와 parser를 구현한다.
3. 4종 fixture를 검증한다.
4. 네 판매처 비교 화면을 확인한다.

## Verification Gate

- [ ] 즉시 할인과 조건부 혜택이 구분된다.
- [ ] 옵션 로딩 실패가 명시적 오류다.
- [ ] 판매자별 오퍼가 분리된다.
- [ ] 네 판매처가 같은 contract를 따른다.
- [ ] 동일 variant만 최저가 비교에 포함된다.

## 동작 확인 증거

- 필수 증거: mapping 표, fixture tests, 네 판매처 비교
- 강의 종료 시 성공 여부뿐 아니라 실행 명령, 변경 diff, 실패·경고를 함께 남긴다.

## 자주 발생하는 문제와 복구

- **조건부 카드가를 기본 판매가로 사용**: 조건을 별도 저장하고 final_price에서 제외한다.
- **옵션 API 실패를 첫 옵션으로 처리**: ambiguous_variant 또는 parse_error로 종료한다.
- **판매자 정보 누락**: listing_id와 seller를 필수 추적 필드로 둔다.

## 체크포인트

- 권장 커밋: `feat: add 11st price research agent`
- 다음 강의 시작 전에 `git status`와 관련 검증을 다시 실행한다.

## 강사 메모

- 브랜드 페이지 구조는 바뀔 수 있어 fixture와 contract를 강의의 안정 기준으로 둔다.
