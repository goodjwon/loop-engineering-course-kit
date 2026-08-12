# 30. 데이터 갱신 Automation, 배포 준비, PR 리뷰

- 구분: 프로젝트 2
- 권장 영상 길이: 19:00
- 시작 멘트: “매출 CSV 갱신을 수동 명령에서 예약 가능한 Automation으로 바꾸고 프로젝트 2를 PR로 마무리하겠습니다.”
- 종료 멘트: “수동 실행으로 검증된 갱신 작업이 예약 실행과 PR 리뷰까지 연결되었습니다.”

## 학습 목표

- 수동 import 명령을 재사용하는 예약 작업을 설계한다.
- 자동화의 로그, 중복 방지, 실패 알림을 정의한다.
- 병렬 PR 리뷰와 배포 전 체크리스트를 완료한다.

## 시작 상태

- 29강 CI가 통과하고 import CLI가 idempotent해야 한다.
- 자동화 실행용 fixture 파일을 준비한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:10 | Automation은 새 로직을 만드는 곳이 아니라 이미 검증된 수동 명령을 일정에 연결하는 곳이다. | 수동 import 명령과 예약 작업 구성을 나란히 보여준다. |
| 2:10–4:45 | 실행 ID, 시작·종료 시각, 입력 파일 hash, inserted/skipped/rejected, 종료 코드를 기록한다. | Automation run record 스키마를 만든다. |
| 4:45–7:15 | Codex Scheduled Task를 사용할 때 로컬 파일 작업은 앱이 실행 중이어야 하고 프로젝트 또는 worktree에서 실행할 수 있음을 설명한다. | Scheduled 화면에서 fixture 갱신 작업을 구성한다. |
| 7:15–9:50 | 대체 경로로 GitHub Actions schedule을 설명하되, 저장 위치와 비밀키 정책이 다르므로 같은 것으로 취급하지 않는다. | workflow_dispatch와 schedule 예시를 보여준다. |
| 9:50–12:10 | 중복 실행 lock, timeout, 재시도 상한, partial failure 판정을 구현한다. | 동시 실행과 오류 CSV를 시뮬레이션한다. |
| 12:10–14:30 | 배포 준비로 환경 변수, health, read-only DB 또는 저장소 선택, 로그 보존을 체크한다. 실제 배포는 선택 보충으로 둔다. | deployment checklist를 채운다. |
| 14:30–17:10 | PR을 보안, 버그, 테스트, 데이터 품질, 접근성 Sub Agent로 병렬 리뷰한다. | 차단 이슈와 후속 이슈를 분리한다. |
| 17:10–19:00 | 검증 보고서, Memory, PR 본문을 갱신하고 `p2-done` 태그를 만든다. | 최종 Checks와 완성 대시보드를 보여준다. |

## Codex 실습 프롬프트

```text
프로젝트 2의 검증된 CSV import 명령을 예약 가능한 Automation으로 감싸라.

필수 기록:
- runId
- startedAt, finishedAt
- input file/hash
- inserted, skipped, rejected
- status and exit code
- error summary without secrets

신뢰성:
- same input idempotency
- overlapping run prevention
- timeout and bounded retry
- manual run command first

Codex Scheduled Task용 실행 프롬프트와 GitHub Actions workflow_dispatch 대안을 문서화해라.
로컬 파일이 필요한 작업의 실행 조건을 명시해라.

그 다음 현재 PR을 보안, 버그, 테스트, 데이터 품질, 접근성 Sub Agent로 병렬 리뷰하고 차단 이슈만 수정해라.
전체 검증과 Memory 갱신 후 PR 요약을 작성해라.
```

## 수강생 실습 지시

1. 수동 자동화 명령을 먼저 실행한다.
2. 실행 기록과 중복 실행 방지를 구현한다.
3. Scheduled Task 또는 workflow_dispatch를 구성한다.
4. 병렬 PR 리뷰와 최종 검증을 완료한다.

## Verification Gate

- [ ] 예약 작업이 수동으로 검증한 동일 명령을 호출한다.
- [ ] 같은 입력 재실행이 중복 데이터를 만들지 않는다.
- [ ] 실행 로그에 비밀키와 원본 민감 데이터가 없다.
- [ ] 부분 실패와 전체 실패 기준이 문서화되어 있다.
- [ ] PR Checks와 수동 대시보드 시나리오가 통과한다.

## 자주 발생하는 문제와 복구

- **예약 환경에서 파일 경로 없음**: 절대 개인 경로를 쓰지 말고 프로젝트 상대 경로와 실행 디렉터리를 명시한다.
- **Automation이 겹쳐 중복**: lock 또는 unique run key로 동시 실행을 막고 DB unique constraint를 유지한다.
- **로컬 Scheduled Task가 컴퓨터 꺼짐으로 미실행**: 실행 조건을 문서화하고 항상 켜진 환경이 필요하면 별도 CI/서버 대안을 선택한다.

## 체크포인트

- 권장 커밋: `automation: schedule verified revenue imports`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
