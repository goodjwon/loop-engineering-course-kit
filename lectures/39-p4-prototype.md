# 39. [최저가 검색기 만들기] 프로젝트 초안 구현

- 구분: 프로젝트 4 · 최저가 검색기
- 원본 재생시간: 25:54
- 원 과정 게시일/마지막 업데이트일: 2026-08-10
- 시작 멘트: “상품·옵션·판매처·관측 가격을 분리한 최저가 검색기 초안을 만들고 이후 네 판매처 Agent가 따를 계약을 고정하겠습니다.”
- 종료 멘트: “판매처별 가격을 같은 상품 옵션 기준으로 비교하고 이력을 저장하는 초안이 완성되었습니다.”

## 학습 목표

- 상품과 옵션, 판매처, 가격 관측 데이터를 분리한다.
- 상품가·배송비·필수 수수료를 포함한 최종 비교 가격을 계산한다.
- 판매처 Agent 공통 출력 계약과 가격 이력 화면을 준비한다.

## 시작 상태

- 합성 상품·판매처 fixture를 준비한다.
- 실제 사이트 수집 전에 로컬 HTML fixture로 구현한다.
- 수집 허용 범위와 우회 금지 원칙을 문서화한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–3:38 | Product, Variant, Retailer, Offer, PriceObservation 관계를 정의한다. | 데이터 모델을 작성한다. |
| 3:38–8:49 | 표시가, 판매가, 배송비, 필수 수수료, 조건부 혜택을 분리한다. | final_price 계산 규칙을 만든다. |
| 8:49–15:18 | 공통 Agent 출력 계약과 수집 상태 enum을 정한다. | retailer contract를 작성한다. |
| 15:18–21:46 | 합성 관측 데이터로 판매처 비교표와 가격 이력을 구현한다. | 정적 UI를 완성한다. |
| 21:46–25:54 | 품절·stale·옵션 불일치·동률을 검증한다. | 오류 fixture와 verifier를 실행한다. |

## 핵심 설계 메모

- 같은 상품명이라도 용량·수량·색상·모델이 다르면 직접 비교하지 않는다.
- 쿠폰·회원가·카드 혜택은 조건부이며 기본 최저가와 분리한다.
- 로그인, CAPTCHA, 접근 제한, 호출 한도 우회를 금지한다.

## Codex 실습 프롬프트

```text
프로젝트 4의 fixture 기반 초안을 구현해라.

데이터 모델:
- products, variants, retailers, observations
- observation: retailer, product_url, variant_key, list_price, sale_price, shipping_fee, mandatory_fee, final_price, conditional_benefits, stock_status, observed_at, collection_status, error_code

화면:
- 동일 variant의 판매처별 final_price 비교
- 최저가·동률 표시
- 가격 관측 시각과 stale 경고
- 품절과 수집 실패 구분
- 가격 이력 목록 또는 차트

검증:
- variant 불일치 비교 금지
- final_price 계산 일치
- stale·품절은 현재 최저가에서 제외
- 조건부 할인은 기본가와 분리

실제 판매처 호출 없이 합성 fixture로 완성해라.
```

## 수강생 실습 지시

1. 데이터 모델과 final_price 규칙을 만든다.
2. 공통 Agent 출력 계약을 정의한다.
3. 비교 UI와 이력을 구현한다.
4. 품절·stale·옵션 오류를 검증한다.

## Verification Gate

- [ ] 동일 variant만 비교한다.
- [ ] 배송비와 필수 수수료가 final_price에 반영된다.
- [ ] 조건부 혜택이 기본 최저가와 분리된다.
- [ ] 품절·수집 실패·stale가 구분된다.
- [ ] 실제 사이트 없이 fixture로 재현 가능하다.

## 동작 확인 증거

- 필수 증거: 데이터 모델, 비교 화면, 오류 fixture 검증
- 강의 종료 시 성공 여부뿐 아니라 실행 명령, 변경 diff, 실패·경고를 함께 남긴다.

## 자주 발생하는 문제와 복구

- **용량이 다른 상품을 비교**: variant_key를 필수로 하고 contract test에서 차단한다.
- **쿠폰가를 모두에게 적용**: 조건과 적용 가능 여부를 별도 필드로 둔다.
- **수집 실패를 품절로 표시**: collection_status와 stock_status를 분리한다.

## 체크포인트

- 권장 커밋: `feat: add price tracker prototype`
- 다음 강의 시작 전에 `git status`와 관련 검증을 다시 실행한다.

## 강사 메모

- 프로젝트 4는 연재 진행중이므로 46강을 “최종 완료”로 표현하지 않는다.
