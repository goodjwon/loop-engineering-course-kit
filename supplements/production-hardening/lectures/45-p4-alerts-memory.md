# 45. 가격 알림과 상품별 Memory 만들기

- 구분: 프로젝트 4
- 권장 영상 길이: 18:00
- 시작 멘트: “가격이 바뀔 때마다 알림을 보내지 않고, 사용자 규칙과 상품별 상태를 기억해 중복·노이즈를 줄이겠습니다.”
- 종료 멘트: “임계값·재고·최저가 변화 규칙이 중복 없이 판정되고 상품별 Memory에 근거가 남습니다.”

## 학습 목표

- AlertRule과 AlertEvent 모델을 정의한다.
- 가격·재입고·신규 최저가 알림의 판정과 cooldown을 구현한다.
- 상품별 Memory에 최근 기준값·알림·소스 상태를 보존한다.

## 시작 상태

- 44강 주기 수집 결과와 가격 이력이 준비되어 있어야 한다.
- 실제 이메일·메신저 발송 대신 console/file notifier를 기본으로 둔다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:05 | 알림은 관측 이벤트가 아니라 의미 있는 상태 전이에 반응한다. 같은 가격을 반복 수집했다고 매번 보내면 안 된다. | 중복 알림과 정상 알림 예시를 비교한다. |
| 2:05–4:35 | AlertRule에 variant, rule type, threshold, seller scope, region, currency, cooldown, enabled를 둔다. | 세 규칙 예시를 작성한다. |
| 4:35–7:00 | rule type은 totalBelow, dropPercentFromReference, restocked, newComparableLow로 제한한다. 조건부 할인은 별도 opt-in 없이는 판정에 쓰지 않는다. | 규칙별 순수 함수 테스트를 만든다. |
| 7:00–9:25 | reference price는 규칙 생성 시 값 또는 최근 확인값으로 명시한다. 과거 최고가를 임의 기준으로 삼지 않는다. | 하락률 기준 예시를 계산한다. |
| 9:25–11:50 | AlertEvent의 dedup key를 ruleId, triggering observation, state transition으로 만들고 cooldown과 acknowledgement를 적용한다. | 같은 Observation 두 번 평가를 확인한다. |
| 11:50–14:20 | 상품별 Memory에는 lastSuccessfulCollection, lastComparableLow, active source failures, recent alerts, unresolved mapping review를 저장한다. 비밀과 개인 정보는 넣지 않는다. | `memory/products/<variant>.json` 예시를 생성한다. |
| 14:20–16:05 | Notifier는 console/file Adapter로 구현하고 실제 채널은 명시적 동의·비밀 관리·rate limit을 갖춘 확장점으로 둔다. | 샘플 alert JSON과 Markdown을 출력한다. |
| 16:05–18:00 | rule evaluation, dedup, cooldown, restock 상태 전이, stale 데이터 억제 테스트를 실행한다. | 알림 기록과 Memory diff를 확인한다. |

## Codex 실습 프롬프트

```text
프로젝트 4의 알림 엔진과 상품별 Memory를 구현해라.

AlertRule:
- ruleId, variantId
- type: totalBelow | dropPercentFromReference | restocked | newComparableLow
- threshold/reference
- seller scope, region, currency
- cooldown
- enabled

AlertEvent:
- eventId, ruleId
- triggeringObservationIds
- previousState, currentState
- reason and calculation
- createdAt
- deliveryStatus
- dedupKey

규칙:
- comparableTotal만 기본 판정에 사용
- stale/reviewRequired/out-of-stock 데이터로 가격 알림 금지
- 조건부 할인은 explicit opt-in 없이는 제외
- 같은 상태 전이에 중복 알림 금지
- cooldown 이후에도 새 관측·새 상태가 없으면 재알림 금지

상품 Memory:
last collection, last comparable low, recent alerts,
source failures, mapping reviews, decisions
비밀·쿠키·개인정보 저장 금지

기본 Notifier는 console/file만 구현하고, 순수 rule tests와 dedup/cooldown/state-transition tests를 작성해라.
```

## 수강생 실습 지시

1. 네 종류 AlertRule fixture를 만든다.
2. 같은 관측을 두 번 평가해 한 Event만 생성되는지 확인한다.
3. 품절→재고 있음 상태 전이를 테스트한다.
4. 상품별 Memory가 최근 최저가와 실패 상태를 갱신하는지 확인한다.

## Verification Gate

- [ ] stale·reviewRequired 데이터가 가격 알림을 만들지 않는다.
- [ ] 조건부 가격은 opt-in 없이 판정에 쓰이지 않는다.
- [ ] 같은 상태 전이가 중복 발송되지 않는다.
- [ ] Memory에 비밀·쿠키·개인정보가 없다.
- [ ] 알림 계산 근거와 관측 ID를 되짚을 수 있다.

## 자주 발생하는 문제와 복구

- **매 수집마다 최저가 알림**: 상태 전이와 dedup key를 기준으로 이벤트를 생성한다.
- **하락률 기준이 계속 바뀜**: reference value와 설정 시각을 Rule에 고정한다.
- **실제 이메일 연동 때문에 실습 중단**: console/file Notifier로 계약을 완성하고 외부 채널은 확장 과제로 둔다.

## 체크포인트

- 권장 커밋: `feat: add deduplicated price alerts and memory`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
