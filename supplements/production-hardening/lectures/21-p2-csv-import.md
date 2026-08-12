# 21. 합성 매출 데이터와 CSV Import 파이프라인

- 구분: 프로젝트 2
- 권장 영상 길이: 18:00
- 시작 멘트: “합성 CSV를 검증하고 SQLite에 반복 실행해도 중복되지 않게 적재하는 첫 데이터 루프를 만들겠습니다.”
- 종료 멘트: “잘못된 행은 이유와 함께 거부되고, 정상 행은 같은 파일을 다시 넣어도 중복되지 않습니다.”

## 학습 목표

- CSV 원본을 도메인 레코드로 파싱·검증한다.
- import 결과에 성공·실패·중복 수를 기록한다.
- idempotent key로 재실행 중복을 방지한다.

## 시작 상태

- `fixtures/revenue.csv`를 원본 그대로 보존한다.
- API 가상환경과 SQLite 경로를 확인한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:10 | 데이터 파이프라인은 읽기, 파싱, 검증, 정규화, 저장, 보고 여섯 단계로 분리한다. | CSV 한 행이 DB 레코드가 되는 흐름을 그린다. |
| 2:10–4:25 | Data Agent에게 열 타입, 필수값, 금액 범위, period 형식, 중복 키를 검토하게 한다. | Sub Agent 결과에서 P0 규칙을 선택한다. |
| 4:25–7:20 | RevenueRecord와 ImportResult 모델을 만들고 CSV 파서를 구현한다. 금액은 float가 아니라 정수로 읽는다. | 정상 행과 잘못된 행 테스트를 먼저 작성한다. |
| 7:20–10:15 | SQLite 테이블과 unique key를 만든다. 같은 period, serviceId, metric source 조합의 정책을 결정한다. | 첫 import와 두 번째 import의 결과를 비교한다. |
| 10:15–12:55 | worker CLI로 파일 경로와 dry-run을 지원한다. 실패 행은 원문 전체 대신 행 번호와 오류 코드만 보고한다. | dry-run, 실제 import, 오류 CSV를 차례로 실행한다. |
| 12:55–15:10 | import summary를 JSON으로 출력하고 검증 보고서에 적재 수를 남긴다. | inserted, skipped, rejected 카운트를 확인한다. |
| 15:10–18:00 | 경계값과 재실행 테스트를 통과시키고 fixture 데이터가 변경되지 않았는지 확인한다. | pytest와 DB 조회 결과를 보여준다. |

## Codex 실습 프롬프트

```text
fixtures/revenue.csv를 SQLite로 적재하는 import pipeline을 구현해라.

요구사항:
- CSV 원본은 수정하지 않는다.
- period는 YYYY-MM 검증
- service_id, service_name, metric 금액, currency 필수
- 금액은 0 이상의 정수
- 알 수 없는 currency와 segment 처리 정책 문서화
- 같은 논리 레코드는 재실행해도 중복 저장하지 않는다.
- dry-run 지원
- 결과는 inserted, skipped, rejected와 행별 오류 코드 반환
- 비정상 행 하나가 전체 파일을 중단시키지 않되 최종 판정 규칙을 명확히 한다.

Data Agent가 스키마와 중복 키를 먼저 검토하게 해라.
단위 테스트와 두 번 연속 import 테스트를 실행해라.
```

## 수강생 실습 지시

1. 정상 fixture import를 실행한다.
2. 한 행을 복사해 중복 재실행 테스트를 만든다.
3. 잘못된 period, 음수 금액, 빈 currency 테스트를 추가한다.
4. ImportResult를 검증 보고서에 기록한다.

## Verification Gate

- [ ] 같은 파일 두 번째 실행에서 새 중복이 생기지 않는다.
- [ ] 금액이 float로 저장되지 않는다.
- [ ] 거부 행에 행 번호와 안정적인 오류 코드가 있다.
- [ ] dry-run이 DB를 바꾸지 않는다.
- [ ] 원본 CSV와 비밀정보가 로그에 과도하게 출력되지 않는다.

## 자주 발생하는 문제와 복구

- **중복 기준이 모호**: PRD의 한 서비스·한 기간·한 출처 규칙으로 unique key를 결정하고 ADR에 남긴다.
- **CSV 인코딩 문제**: UTF-8 BOM을 허용하는 읽기 방식과 명시적 오류 메시지를 사용한다.
- **한 행 오류로 전체 롤백**: 행별 검증과 트랜잭션 정책을 분리하고 최종 실패 기준을 문서화한다.

## 체크포인트

- 권장 커밋: `feat: add idempotent revenue CSV import`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
