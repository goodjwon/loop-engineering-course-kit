# Automation Runbook

- 모든 Automation은 fixture 모드에서 먼저 성공시킨다.
- 실행마다 runId, 실행 시각(timezone 포함), 처리 건수, 종료 상태를 `logs/automation/`에 기록한다.
- 실행 순서는 조사 → 정규화 → 검증 → 파일 갱신 → diff 검토 → commit/push → 결과 보고를 지킨다.
- 검증 실패 시 데이터 파일을 부분 갱신하지 않는다 (임시 파일 작성 → 검증 → 원자적 교체).
- 같은 입력의 재실행이 중복 데이터를 생성하지 않게 멱등성 키를 사용한다.
- 일부 소스 실패(partial failure)와 전체 실패를 구분해 보고한다.
- 비밀값은 환경 변수에만 두고 로그·프롬프트에 남기지 않는다.
- 원격 쓰기 전 `./scripts/verify.sh`를 통과시킨다.
