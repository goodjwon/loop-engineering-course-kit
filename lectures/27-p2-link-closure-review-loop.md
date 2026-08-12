# 27. Loop 2 - 웹서비스 링크 연결 검수 & 폐업 상태 판단 서브 에이전트를 구현하고 매일 검수하기

- 구분: 프로젝트 2 · 웹서비스 매출 대시보드
- 원본 재생시간: 19:48
- 원 과정 게시일/마지막 업데이트일: 2026-08-10
- 시작 멘트: “Loop 2에서는 웹서비스 링크를 검수하고 폐업 상태를 보수적으로 판단하는 전용 Agent와 일일 검수 작업을 만듭니다.”
- 종료 멘트: “링크 상태와 폐업 판정을 분리하고 다중 근거를 요구하는 Loop 2가 구성되었습니다.”

## 학습 목표

- 링크 응답 상태와 서비스 운영 상태를 분리한다.
- link-checker와 closure-checker의 판정 기준을 설계한다.
- 매일 기존 기업을 재검수하되 오탐으로 상태를 덮어쓰지 않게 한다.

## 시작 상태

- companies.json에 official_url과 service_status가 있어야 한다.
- 정상·리디렉션·403·404·종료 공지 fixture를 준비한다.
- 실제 사이트 호출은 속도 제한과 정책을 확인한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:47 | HTTP 상태, DNS, 리디렉션, 로그인 요구를 링크 상태로 분류한다. | link status enum을 만든다. |
| 2:47–6:44 | 폐업은 공식 종료 공지, 최근 활동, 대체 서비스 등 다중 근거로 판단한다. | closure evidence 규칙을 작성한다. |
| 6:44–11:41 | link-checker와 closure-checker를 별도 Agent로 설정한다. | 두 Agent의 입력·출력과 권한을 작성한다. |
| 11:41–16:38 | fixture로 오탐 사례를 검증한다. | 403과 일시 장애가 폐업으로 판정되지 않는지 확인한다. |
| 16:38–19:48 | 기존 기업을 배치로 재검수하는 Loop 2와 변경 승인 절차를 만든다. | dry-run 보고서와 상태 diff를 확인한다. |

## 핵심 설계 메모

- link_status와 service_status는 다른 필드다.
- 한 번의 실패로 폐업 상태를 확정하지 않는다.
- 상태 변경에는 근거 URL, 관측 시각, 이전 상태가 필요하다.

## Codex 실습 프롬프트

```text
Loop 2를 설계해라.

link-checker 출력:
- company_id, checked_url, http_status, final_url, link_status, checked_at, error

closure-checker 출력:
- company_id, proposed_service_status, evidence_urls[], confidence, reason_codes[], open_questions[]

정책:
- 403/429/timeout/DNS 일시 오류는 폐업 근거가 아니다.
- 리디렉션은 최종 URL과 서비스 연속성을 확인한다.
- 폐업 또는 종료 판정은 공식 공지 등 복수 근거가 필요하다.
- 상태 변경은 staging에 제안하고 data-validator 검수 후 반영한다.
- 요청 속도 제한과 bounded retry를 사용한다.

먼저 fixture로 dry-run하고 실제 사이트 호출은 승인된 소스만 사용해라.
```

## 수강생 실습 지시

1. 링크 상태와 서비스 상태 enum을 분리한다.
2. 두 검수 Agent를 만든다.
3. 오류 fixture로 오탐을 확인한다.
4. Loop 2 dry-run과 상태 diff를 검토한다.

## Verification Gate

- [ ] 403·429·timeout이 폐업으로 판정되지 않는다.
- [ ] 폐업 판정에 복수 근거와 confidence가 있다.
- [ ] 상태 변경 전 이전 값과 근거를 기록한다.
- [ ] 실제 호출에 속도 제한과 재시도 상한이 있다.
- [ ] 검수 전 원본 상태를 덮어쓰지 않는다.

## 동작 확인 증거

- 필수 증거: 상태 모델, Agent 설정, fixture dry-run, 상태 변경 보고서
- 강의 종료 시 성공 여부뿐 아니라 실행 명령, 변경 diff, 실패·경고를 함께 남긴다.

## 자주 발생하는 문제와 복구

- **HEAD 요청만으로 오판**: 필요하면 제한된 GET과 리디렉션 결과를 함께 본다.
- **도메인 변경을 폐업으로 판정**: 공식 리디렉션과 브랜드 연속성을 확인한다.
- **일시 장애가 대량 폐업으로 반영**: 배치 임계값과 수동 검토 게이트를 둔다.

## 체크포인트

- 권장 커밋: `feat: add link and closure review loop`
- 다음 강의 시작 전에 `git status`와 관련 검증을 다시 실행한다.

## 강사 메모

- 특정 사이트에 과도한 요청을 보내지 않으며 약관·robots·공개 API를 우선한다.
