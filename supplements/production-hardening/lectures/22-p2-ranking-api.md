# 22. 기간별 매출 순위·추세 API 구현

- 구분: 프로젝트 2
- 권장 영상 길이: 20:00
- 시작 멘트: “적재된 데이터를 같은 비교 기준으로만 묶어 순위와 추세 API를 구현하겠습니다.”
- 종료 멘트: “기간 순위와 서비스 추세가 명시적 계약과 오류 모델로 제공됩니다.”

## 학습 목표

- ranking, timeseries, compare API를 구현한다.
- 쿼리 검증과 빈 결과를 오류와 구분한다.
- 응답에 지표 정의와 데이터 기준 시각을 포함한다.

## 시작 상태

- 21강 import가 완료된 SQLite를 사용한다.
- PRD의 순위·증감률 규칙을 다시 확인한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:05 | API는 차트 모양이 아니라 사용자 질문을 표현한다. “이 달 순위”, “한 서비스 추세”, “여러 서비스 비교”를 세 엔드포인트로 나눈다. | 세 API 요청·응답 예시를 보여준다. |
| 2:05–4:50 | API Agent에게 필수·선택 쿼리, 오류 코드, pagination 필요 여부를 검토하게 한다. MVP에서는 작은 fixture라 pagination을 범위 밖으로 둘 수 있다. | 계약 검토 결과를 승인한다. |
| 4:50–8:05 | ranking API를 구현한다. period, metric, currency가 필수이고 segment는 선택이다. | 정상과 잘못된 period 테스트를 통과시킨다. |
| 8:05–11:05 | timeseries API를 구현하고 누락 기간을 0으로 임의 채우지 않는다. 데이터가 없는 달은 absent로 표현한다. | 세 달 데이터 응답과 빈 구간을 확인한다. |
| 11:05–14:05 | compare API는 serviceIds, from, to, metric, currency를 받는다. 서로 다른 통화 요청은 거부한다. | 복수 서비스 비교와 잘못된 범위 테스트를 보여준다. |
| 14:05–16:30 | 응답 meta에 source, generatedAt, metricDefinition을 포함하고 lastUpdated를 계산한다. | OpenAPI 스키마와 실제 JSON을 비교한다. |
| 16:30–18:20 | 쿼리 성능과 인덱스를 작은 데이터에서도 설명한다. 불필요한 N+1 조회를 점검한다. | SQL 로그 또는 쿼리 계획을 간단히 확인한다. |
| 18:20–20:00 | API 전체 테스트와 수동 curl/OpenAPI 호출을 실행한다. | 검증 결과를 문서에 기록한다. |

## Codex 실습 프롬프트

```text
프로젝트 2의 읽기 API를 구현해라.

필수 엔드포인트:
- GET /api/revenue/ranking?period=&metric=&currency=&segment=
- GET /api/revenue/timeseries?serviceId=&metric=&currency=
- GET /api/revenue/compare?serviceIds=&from=&to=&metric=&currency=

규칙:
- 같은 metric, currency, period 안에서만 비교
- 누락 기간을 0으로 만들지 않는다.
- 빈 결과는 200과 빈 data로 반환하되 meta에 조건을 보존한다.
- 잘못된 period, date range, metric, currency는 안정적인 4xx 오류 코드
- 응답 meta에 source, generatedAt, metricDefinition, lastUpdated
- 쿼리 수와 인덱스를 점검

API 계약 Sub Agent가 먼저 요청·응답과 오류를 검토하게 해라.
API 테스트와 OpenAPI 스키마 검증을 실행해라.
```

## 수강생 실습 지시

1. 세 엔드포인트의 정상 요청을 저장한다.
2. 잘못된 period, 역전된 범위, 다른 통화 비교를 테스트한다.
3. 빈 결과와 오류 응답을 구분해 확인한다.
4. 응답 meta와 데이터 기준 시각을 검증한다.

## Verification Gate

- [ ] 순위 API가 필수 비교 기준 없이는 실행되지 않는다.
- [ ] 추세에서 누락 데이터를 0으로 위조하지 않는다.
- [ ] 다른 통화 비교가 자동 환산되지 않는다.
- [ ] 빈 결과는 정상적인 빈 data이고 잘못된 입력은 4xx다.
- [ ] OpenAPI 계약과 테스트가 일치한다.

## 자주 발생하는 문제와 복구

- **UI 편의를 위해 API가 모든 통화를 합침**: currency 필수 조건을 되살리고 환율 기능을 범위 밖으로 유지한다.
- **빈 결과를 404로 처리**: 유효한 검색의 빈 컬렉션은 200으로 두고 리소스 식별자 오류와 구분한다.
- **응답 필드가 엔드포인트마다 다름**: 공통 envelope과 도메인 타입을 재사용한다.

## 체크포인트

- 권장 커밋: `feat: add revenue ranking and trend APIs`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
