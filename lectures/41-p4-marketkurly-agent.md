# 41. Sub Agent 2 - 마켓컬리 가격 조사 에이전트 만들기

- 구분: 프로젝트 4 · 최저가 검색기
- 원본 재생시간: 06:40
- 원 과정 게시일/마지막 업데이트일: 2026-08-10
- 시작 멘트: “두 번째 판매처인 마켓컬리 가격 조사 Agent를 공통 계약에 맞춰 빠르게 추가하겠습니다.”
- 종료 멘트: “마켓컬리의 단위·수량·배송 조건을 정규화한 두 번째 판매처 Adapter가 추가되었습니다.”

## 학습 목표

- 마켓컬리 fixture의 가격·단위·재고를 공통 계약으로 변환한다.
- 새벽배송 등 배송 조건을 기본 배송비와 구분한다.
- 올리브영 Agent와 동일 contract test를 재사용한다.

## 시작 상태

- 40강 공통 parser interface와 tests를 준비한다.
- 마켓컬리 성공·품절 fixture를 준비한다.
- 짧은 강의이므로 공통 코드 재사용에 집중한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–0:56 | 판매처별 차이와 공통 계약을 비교한다. | mapping 표를 짧게 작성한다. |
| 0:56–2:16 | marketkurly-price-researcher 설정을 복제하지 않고 공통 규칙을 참조한다. | Agent 설정을 만든다. |
| 2:16–3:56 | 상품명·variant·가격·재고·배송 정보를 파싱한다. | fixture parser를 구현한다. |
| 3:56–5:36 | 공통 contract test와 품절 fixture를 실행한다. | 두 테스트 결과를 확인한다. |
| 5:36–6:40 | staging 결과를 비교 화면에 반영한다. | 판매처 두 곳의 가격을 확인한다. |

## 핵심 설계 메모

- 최소 주문금액·배송 멤버십 등 조건을 일반 배송비와 분리한다.
- 상품 단위와 수량이 다른 경우 variant_key가 달라야 한다.

## Codex 실습 프롬프트

```text
marketkurly-price-researcher Sub Agent와 fixture parser를 추가해라.
- 기존 retailer observation contract를 변경하지 마라.
- 상품명, variant, 정상가, 판매가, 배송 조건, 재고, observed_at을 추출해라.
- 최소 주문금액·멤버십·배송 가능 지역은 conditional_shipping에 기록해라.
- 품절과 parse_error를 구분해라.
- 올리브영과 같은 contract test suite를 실행해라.
- 실제 사이트 호출은 하지 마라.
```

## 수강생 실습 지시

1. mapping 표를 작성한다.
2. Agent와 parser를 추가한다.
3. 공통 contract test를 실행한다.
4. 두 판매처 비교를 확인한다.

## Verification Gate

- [ ] 기존 공통 contract가 변경되지 않았다.
- [ ] variant 단위·수량이 보존된다.
- [ ] 배송 조건이 구조화되어 있다.
- [ ] 품절과 파싱 오류가 구분된다.

## 동작 확인 증거

- 필수 증거: mapping 표, 공통 contract test, 비교 화면
- 강의 종료 시 성공 여부뿐 아니라 실행 명령, 변경 diff, 실패·경고를 함께 남긴다.

## 자주 발생하는 문제와 복구

- **배송비를 항상 0으로 처리**: 조건부 무료배송과 기본 배송 규칙을 분리한다.
- **단위 누락**: variant_key 생성 전에 필수 단위를 검증한다.

## 체크포인트

- 권장 커밋: `feat: add Market Kurly price research agent`
- 다음 강의 시작 전에 `git status`와 관련 검증을 다시 실행한다.

## 강사 메모

- 6분 40초에 맞춰 공통 구조 재사용과 차이점만 시연한다.
