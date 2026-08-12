# 44. 스케줄링·재시도·멱등성·관측성 구현

- 구분: 프로젝트 4
- 권장 영상 길이: 18:00
- 시작 멘트: “주기적 수집이 판매처를 과도하게 호출하거나 중복 이력을 만들지 않도록 실행 제어와 관측성을 구현하겠습니다.”
- 종료 멘트: “수집 작업이 source별 한도 안에서 재시도되고, 중복 없이 결과와 오류를 추적할 수 있습니다.”

## 학습 목표

- source별 주기·동시성·rate limit 정책을 설정한다.
- job·attempt·observation의 멱등성과 오류 분류를 구현한다.
- 구조화 로그와 run dashboard용 summary를 만든다.

## 시작 상태

- 41강 Adapter와 42강 저장·비교 흐름이 단일 명령으로 실행되어야 한다.
- fixture 모드에서는 clock과 실패 응답을 주입할 수 있어야 한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:00 | 주기적 수집의 목표는 자주 호출하는 것이 아니라 정해진 신선도를 최소 부하로 만족하는 것이다. | source별 refresh interval 표를 보여준다. |
| 2:00–4:25 | Scheduler는 due offer를 선택하고 seller별 concurrency와 최소 간격을 적용한다. 한 seller의 backlog가 다른 seller를 막지 않게 한다. | 큐와 source lane 구조를 그린다. |
| 4:25–6:50 | jobId와 idempotency key를 실행일·offer·scheduled slot으로 만든다. 재시도 attempt는 늘어도 Observation 중복은 생기지 않는다. | 동일 slot 재실행 테스트를 만든다. |
| 6:50–9:20 | timeout·429·5xx만 제한 재시도하고 401/403·계약 파싱 오류·reviewRequired는 운영 개입 상태로 분류한다. | 오류 매트릭스와 retry schedule을 보여준다. |
| 9:20–11:45 | circuit breaker 또는 source pause로 지속 실패 판매처 호출을 잠시 멈춘다. 자동 복구 조건과 수동 재개 명령을 둔다. | 연속 실패 fixture로 pause를 재현한다. |
| 11:45–14:15 | 로그에는 runId, sellerId, offerId, stage, status, duration, errorCode를 구조화해 남기고 가격 원문·토큰·쿠키는 제외한다. | JSON log와 run summary를 확인한다. |
| 14:15–16:15 | 지표는 due, attempted, succeeded, unchanged, failed, rate_limited, stale count와 source별 지연이다. 숫자가 관측 수와 일치하는지 검증한다. | fixture run의 지표를 손으로 대조한다. |
| 16:15–18:00 | 가상 clock으로 schedule, backoff, circuit 상태를 빠르게 테스트하고 자동화 문서를 갱신한다. | 시간 대기 없는 전체 테스트를 실행한다. |

## Codex 실습 프롬프트

```text
프로젝트 4 수집 스케줄러와 관측성을 구현해라.

설정 단위:
- seller refresh interval
- minimum request interval
- max concurrency
- max attempts
- backoff base/cap
- stale threshold
- circuit open threshold/cooldown

실행 모델:
- due offers selection
- jobId = seller/offer/scheduled slot
- attempts 기록
- Observation 저장은 idempotent
- source별 partial progress

재시도:
retryable = timeout, 429, selected 5xx
non-retryable = 401/403, invalid contract, mapping review
Retry-After 우선, bounded exponential backoff + jitter

관측성:
structured logs without secrets/raw payloads
run summary: due, attempted, succeeded, unchanged, failed,
rateLimited, stale, duration, source status

주입 가능한 clock과 fake transport로 실제 대기 없는 schedule/backoff/circuit/idempotency 테스트를 만들어라.
```

## 수강생 실습 지시

1. source별 주기와 동시성 설정을 작성한다.
2. 동일 scheduled slot을 두 번 실행해 Observation 중복을 확인한다.
3. 429와 연속 5xx로 backoff와 circuit pause를 재현한다.
4. run summary 수치를 DB와 대조한다.

## Verification Gate

- [ ] seller별 최소 호출 간격과 동시성 제한이 적용된다.
- [ ] 재시도 attempt가 Observation 중복을 만들지 않는다.
- [ ] 401/403이 무한 재시도되지 않는다.
- [ ] 로그에 비밀·쿠키·전체 payload가 없다.
- [ ] 가상 clock 테스트가 실제 sleep 없이 통과한다.

## 자주 발생하는 문제와 복구

- **모든 판매처에 같은 주기 적용**: Data Source Register와 설정에서 seller별 정책을 분리한다.
- **실패할수록 더 자주 호출**: bounded backoff와 circuit pause를 적용하고 수동 개입 상태를 만든다.
- **지표가 로그와 DB 수와 다름**: run manifest의 상태 전이를 단일 집계 원천으로 사용하고 invariant 테스트를 추가한다.

## 체크포인트

- 권장 커밋: `feat: add resilient price collection scheduler`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
