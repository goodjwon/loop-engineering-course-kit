# 42. Sub Agent 3 - G마켓 가격조사 에이전트 만들기

- 구분: 프로젝트 4 · 최저가 검색기
- 원본 재생시간: 36:00
- 원 과정 게시일/마지막 업데이트일: 2026-08-10
- 시작 멘트: “세 번째 판매처인 G마켓은 옵션가·배송비·판매자 정보가 복잡하므로 긴 강의로 구조와 검증을 단계별로 만들겠습니다.”
- 종료 멘트: “G마켓의 옵션별 가격과 배송비를 공통 계약으로 정규화하고 실패 fixture까지 검증하는 Agent가 완성되었습니다.”

## 학습 목표

- G마켓 fixture에서 판매자·옵션·기본가·추가금·배송비를 분리한다.
- 다중 옵션과 선택 전 가격의 모호성을 처리한다.
- 파서 실패·옵션 불일치·가격 계산 오류를 contract test로 잡는다.

## 시작 상태

- G마켓 성공, 옵션 추가금, 가격 누락, 구조 변경 fixture를 준비한다.
- 비교 대상 variant를 명확히 정의한다.
- 실제 사이트 호출보다 저장된 fixture를 주 실습으로 사용한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–5:03 | 페이지의 대표가와 실제 선택 옵션 가격이 다를 수 있음을 설명한다. | fixture에서 가격 요소를 표시한다. |
| 5:03–12:15 | 판매자, 상품 ID, option path, base price, option delta, shipping을 mapping한다. | G마켓 전용 중간 모델을 만든다. |
| 12:15–21:15 | gmarket-price-researcher와 parser를 구현하고 선택 옵션을 명시적으로 입력받게 한다. | Agent 설정과 parser를 작성한다. |
| 21:15–30:15 | 다중 옵션 조합과 추가금, 배송비, 조건부 쿠폰을 계산한다. | final_price 계산 과정을 로그로 확인한다. |
| 30:15–36:00 | 성공·가격 누락·옵션 변경 fixture와 공통 contract test를 실행한다. | 회귀 테스트와 staging 결과를 검토한다. |

## 핵심 설계 메모

- 대표 최저가를 특정 variant 가격으로 오인하지 않는다.
- 선택 옵션을 재현할 수 없으면 ambiguous_variant로 실패한다.
- 판매자별 배송비와 묶음 배송 조건을 구조화한다.
- 복잡한 쿠폰은 조건부 혜택으로 두고 기본 final_price에 자동 적용하지 않는다.

## Codex 실습 프롬프트

```text
gmarket-price-researcher Sub Agent와 fixture parser를 구현해라.

입력에는 target variant를 명시한다.
중간 추출:
- listing_id, seller_name
- product_name
- option_path[]
- base_price
- option_price_delta
- sale_price_before_conditional_discount
- shipping_fee, shipping_condition
- stock_status

출력은 공통 retailer observation contract로 변환한다.

규칙:
- 대표 최저가를 target variant 가격으로 사용하지 않는다.
- 옵션 선택이 모호하면 ambiguous_variant
- 필수 가격 요소 누락이면 parse_error
- 쿠폰·카드·회원 혜택은 conditional_benefits
- final_price 계산식과 각 구성요소를 로그에 남김
- 성공/옵션추가금/누락/구조변경 fixture contract test
- 로그인·CAPTCHA·차단 우회 금지

원본 가격 이력에는 검수 통과 후에만 반영해라.
```

## 수강생 실습 지시

1. 가격·옵션 요소를 mapping한다.
2. 전용 중간 모델과 Agent를 만든다.
3. final_price 계산을 구현한다.
4. 네 종류 fixture와 contract test를 실행한다.

## Verification Gate

- [ ] target variant가 명시되고 재현 가능하다.
- [ ] base price·option delta·shipping이 분리된다.
- [ ] 조건부 혜택이 기본 final_price에 섞이지 않는다.
- [ ] 모호한 옵션과 필드 누락이 실패한다.
- [ ] 공통 contract test가 통과한다.

## 동작 확인 증거

- 필수 증거: 중간 모델, 계산 로그, 4종 fixture contract test
- 강의 종료 시 성공 여부뿐 아니라 실행 명령, 변경 diff, 실패·경고를 함께 남긴다.

## 자주 발생하는 문제와 복구

- **대표가와 옵션가 혼동**: 선택 옵션의 DOM/fixture 경로와 계산 로그를 확인한다.
- **배송비가 판매자별로 다름**: seller와 shipping condition을 observation에 저장한다.
- **옵션 텍스트만 같고 수량이 다름**: 정규화된 variant_key와 원문 option_path를 함께 보존한다.

## 체크포인트

- 권장 커밋: `feat: add Gmarket price research agent`
- 다음 강의 시작 전에 `git status`와 관련 검증을 다시 실행한다.

## 강사 메모

- 36분 강의의 핵심은 실사이트 선택자 암기보다 옵션 가격 모델과 재현 fixture다.
