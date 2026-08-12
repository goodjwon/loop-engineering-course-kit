# 38. 환각 방지 Verification Loop와 최종 PR

- 구분: 프로젝트 3
- 권장 영상 길이: 16:00
- 시작 멘트: “리포트가 그럴듯한지가 아니라 모든 주장과 숫자가 원본·계산·출처로 되짚어지는지 최종 검증하겠습니다.”
- 종료 멘트: “의도적인 오류 주입까지 통과한 검증 루프와 리뷰 가능한 프로젝트 3 PR이 완성되었습니다.”

## 학습 목표

- claim-to-evidence, metric, temporal, language 검증기를 통합한다.
- 오류를 주입해 검증기의 실패 능력을 확인한다.
- 최종 PR에 범위·근거·제약·재현 명령을 기록한다.

## 시작 상태

- 35~37강 테스트와 샘플 일일 리포트를 준비한다.
- clean branch와 PR 템플릿을 확인한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:05 | Verifier가 통과만 하는 것을 보는 것으로는 부족하다. 일부러 틀린 주장·깨진 URL·미래 시각·잘못된 계산을 넣어 실패하는지 본다. | 오류 주입 매트릭스를 보여준다. |
| 2:05–4:35 | Claim Verifier는 모든 문장 claimId와 evidenceIds를 확인하고, 존재하지 않는 근거와 사용되지 않은 고위험 claim을 잡는다. | dangling citation 테스트를 실행한다. |
| 4:35–7:00 | Metric Verifier는 후보 수치와 원시 fixture를 재계산한다. ReportModel의 수치를 그대로 신뢰하지 않는다. | 거래량 배수를 1개 변조해 실패를 확인한다. |
| 7:00–9:20 | Temporal Verifier는 publishedAt, dataAsOf, reportDate의 순서를 검사하고 timezone 누락을 거부한다. | 미래 기사 시각 테스트를 실행한다. |
| 9:20–11:35 | Language Verifier는 원인 단정, 확실성 과장, 매수·매도, 목표가, 전망 표현과 면책문구 누락을 찾는다. | 금지문구 fixture를 검증한다. |
| 11:35–13:25 | 전체 verify 명령이 lint, type, unit, integration, report contract, secret scan을 묶고 단계별 결과를 출력하게 한다. | `scripts/verify` 결과를 확인한다. |
| 13:25–14:45 | 독립 Reviewer Sub Agent에게 PR diff만 읽게 하고 P0/P1을 받는다. 기능 추가 제안은 이번 PR에서 분리한다. | 리뷰 의견을 수정·후속 이슈로 분류한다. |
| 14:45–16:00 | PR 본문에 문제, 아키텍처, 실행법, fixture 한계, 실제 데이터 연결 조건, 안전 가드레일, 검증 증거를 작성한다. | 최종 diff와 PR 체크리스트를 제출한다. |

## Codex 실습 프롬프트

```text
프로젝트 3의 독립 Verification Loop와 최종 PR 준비를 수행해라.

검증기:
- claim verifier: 모든 claim의 evidenceIds 존재·유효성
- metric verifier: 원시 레코드에서 후보 지표 재계산
- temporal verifier: timezone, publishedAt <= dataAsOf/report generation 규칙
- language verifier: 원인 단정, 투자 추천, 목표가, 미래 전망, 과도한 확신 탐지
- report contract verifier: JSON/Markdown/HTML 핵심 수와 citation 일치
- secret/log scan

반드시 오류 주입 테스트를 만들어 다음이 실패하는지 보여라.
- 존재하지 않는 evidenceId
- 변조된 거래량 배수
- reportDate 이후의 미래 근거
- “반드시 상승”, “매수”, “목표가” 표현
- HTML citation 한 건 누락

전체 검증 명령을 scripts/verify에 연결하고, Reviewer Sub Agent는 읽기 전용으로 PR diff를 검토하게 해라.
PR 본문에는 데이터가 합성 fixture이며 투자 조언이 아니라는 점과 live source 전제 조건을 명시해라.
```

## 수강생 실습 지시

1. 다섯 가지 오류 주입 테스트가 실제로 실패하는 장면을 남긴다.
2. 오류를 원복한 뒤 전체 검증을 통과한다.
3. Reviewer Agent P0/P1을 처리한다.
4. PR 템플릿에 재현 명령과 안전 범위를 작성한다.

## Verification Gate

- [ ] Verifier가 의도적으로 심은 오류를 모두 탐지한다.
- [ ] 수치를 ReportModel이 아닌 원시 데이터에서 재계산한다.
- [ ] 모든 형식의 citation 수와 claim 연결이 맞는다.
- [ ] 비밀정보가 diff·log·artifact에 없다.
- [ ] PR이 합성 데이터와 비투자조언 범위를 분명히 밝힌다.

## 자주 발생하는 문제와 복구

- **금지문구 검사가 단순 문자열 하나뿐**: 형태 변형·공백·동의 표현 fixture를 추가하고 규칙 기반 검사를 문서화한다.
- **Verifier가 생성 코드와 같은 함수만 재사용**: 독립 계산 경로 또는 golden fixture로 공통 버그 가능성을 줄인다.
- **리뷰 중 기능이 계속 추가됨**: P0/P1 버그만 반영하고 개선안은 후속 이슈로 분리한다.

## 체크포인트

- 권장 커밋: `test: complete anti-hallucination verification loop`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
