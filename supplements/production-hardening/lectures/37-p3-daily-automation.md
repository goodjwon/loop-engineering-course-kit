# 37. 매일 실행되는 자동화와 보존 정책 구성

- 구분: 프로젝트 3
- 권장 영상 길이: 16:00
- 시작 멘트: “수동 실행되던 파이프라인을 매일 같은 조건으로 실행하고 실패를 추적할 수 있는 자동화로 바꾸겠습니다.”
- 종료 멘트: “예정된 시각에 중복 없이 실행되고, 성공·부분성공·실패와 보존 상태가 기록됩니다.”

## 학습 목표

- 일일 파이프라인을 하나의 idempotent 명령으로 묶는다.
- Scheduled Task 또는 OS 스케줄러 실행 지침을 만든다.
- run manifest, lock, 재시도, 보존 정책을 구현한다.

## 시작 상태

- 36강 전체 파이프라인을 로컬 명령 한 번으로 완료할 수 있어야 한다.
- 자동화 실행 계정의 데이터·네트워크 권한을 확인한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:00 | 자동화 대상은 UI 클릭이 아니라 `collect → detect → evidence → analyze → verify → report` 명령이다. | 단일 CLI와 단계별 exit code를 보여준다. |
| 2:00–4:20 | 거래일·timezone·마감 후 지연 시간을 설정한다. 휴장일 정책은 skip과 정상 manifest로 남긴다. | Asia/Seoul 기준 예시 설정을 작성한다. |
| 4:20–6:35 | runId, 입력 기준시각, 단계별 상태, 레코드 수, 오류 코드를 manifest에 기록한다. 비밀값과 원문은 로그에 남기지 않는다. | run-manifest.json 예시를 생성한다. |
| 6:35–8:45 | 같은 reportDate의 동시 실행을 lock으로 막고 재실행은 기존 성공 결과를 덮지 않는다. `--force`는 명시적으로 분리한다. | 동시 실행 테스트와 재실행 결과를 확인한다. |
| 8:45–11:05 | 일시적 네트워크 오류만 지수 backoff로 재시도하고, 인증·계약 오류는 즉시 실패한다. 소스 일부 실패는 partial success다. | 오류 분류 표와 모의 실패를 보여준다. |
| 11:05–13:20 | Codex Scheduled Task를 사용할 때 로컬 프로젝트·worktree 실행 조건과 앱 실행 상태를 설명한다. 대안으로 cron/Task Scheduler 명령 예시를 문서화한다. | 자동화 프롬프트와 로컬 실행 디렉터리를 확인한다. |
| 13:20–14:45 | 리포트·로그·원본 캐시의 보존 기간을 분리하고 오래된 artifact 삭제는 dry-run부터 실행한다. | retention dry-run 결과를 확인한다. |
| 14:45–16:00 | 수동 dry-run, 실패 주입, 재실행, manifest 검증까지 자동화 체크리스트를 통과시킨다. | 예정 작업 설정과 최종 검증을 기록한다. |

## Codex 실습 프롬프트

```text
프로젝트 3 전체를 일일 배치 명령으로 구성해라.

명령 예:
python -m workers.daily_report --date YYYY-MM-DD --config config/local.toml

단계:
collect_market -> detect_candidates -> collect_evidence -> analyze -> verify -> render

필수 기능:
- timezone과 거래일 정책
- runId와 run-manifest.json
- 단계별 status, counts, startedAt, endedAt, errorCodes
- 같은 날짜 동시 실행 lock
- 성공 결과를 기본 재실행으로 덮어쓰지 않는 idempotency
- retryable/non-retryable 오류 분류와 bounded backoff
- partial success 표현
- dry-run과 fixture mode
- artifact/log/cache 별 retention dry-run
- secret과 원문 본문 로그 금지

Codex Scheduled Task용 프롬프트와 OS cron/Task Scheduler 대안 명령을 docs/automation.md에 작성해라.
시간을 기다리는 테스트 대신 주입 가능한 clock과 fixture로 자동화 테스트를 만들어라.
```

## 수강생 실습 지시

1. 전체 파이프라인을 단일 fixture 명령으로 실행한다.
2. 같은 날짜를 두 번 실행해 중복 방지를 확인한다.
3. 한 소스에 일시적 실패를 주입해 partial success와 재시도를 확인한다.
4. 보존 삭제를 dry-run으로 실행한다.

## Verification Gate

- [ ] 자동화가 UI 조작에 의존하지 않는다.
- [ ] 같은 날짜 동시 실행이 두 리포트를 만들지 않는다.
- [ ] 인증 오류가 무한 재시도되지 않는다.
- [ ] manifest가 단계별 결과와 데이터 기준시각을 보존한다.
- [ ] retention이 dry-run 없이 처음부터 삭제하지 않는다.

## 자주 발생하는 문제와 복구

- **Scheduled Task가 로컬 파일을 못 찾음**: 실행 프로젝트와 worktree 모드를 확인하고 절대 경로 의존을 제거한다.
- **컴퓨터가 꺼져 작업 미실행**: 로컬 자동화의 실행 조건을 문서화하고 필요 시 항상 켜진 서버/CI로 이전하는 운영 결정을 남긴다.
- **재실행이 기존 리포트를 덮어씀**: runId 디렉터리와 성공 marker를 사용하고 `--force`만 명시적 갱신을 허용한다.

## 체크포인트

- 권장 커밋: `feat: automate daily stock report pipeline`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 자동화 도구의 현재 동작 조건은 공식 문서를 촬영 직전에 다시 확인합니다.
