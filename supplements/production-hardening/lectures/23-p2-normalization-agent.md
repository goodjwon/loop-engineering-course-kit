# 23. 데이터 정규화·검증 Sub Agent 만들기

- 구분: 프로젝트 2
- 권장 영상 길이: 18:00
- 시작 멘트: “새 데이터가 들어올 때마다 같은 규칙으로 품질을 판정하는 독립 검증 Agent를 만들겠습니다.”
- 종료 멘트: “정규화 규칙과 품질 리포트가 구현 코드에서 분리되어 다음 데이터 소스에도 재사용됩니다.”

## 학습 목표

- 정규화와 비즈니스 계산을 분리한다.
- 데이터 품질 규칙을 기계 판정 가능한 형태로 만든다.
- Sub Agent가 코드 수정 없이 품질 리포트를 생성하게 한다.

## 시작 상태

- 정상 fixture와 오류를 포함한 임시 CSV를 준비한다.
- 현재 import 테스트 결과를 기록한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:00 | 정규화 Agent의 목표는 값을 “예쁘게” 바꾸는 것이 아니라 비교 가능 여부를 판정하는 것이다. | raw → normalized → validated → stored 단계를 보여준다. |
| 2:00–4:35 | Data Agent 입력에 스키마, 허용 범위, source 정책, 샘플을 주고 출력은 issue code, severity, row, evidence로 제한한다. | Sub Agent 프롬프트를 구성한다. |
| 4:35–7:30 | 통화 대문자화, 문자열 공백 제거처럼 안전한 정규화와 서비스명 추정처럼 위험한 보정을 구분한다. | 자동 수정 가능·불가 표를 만든다. |
| 7:30–10:25 | 품질 규칙을 Python 함수 또는 선언적 목록으로 구현한다. duplicate, invalid period, negative amount, unknown metric을 포함한다. | 오류 fixture로 리포트를 생성한다. |
| 10:25–13:10 | severity를 error, warning, info로 나누고 저장 허용 기준을 정한다. warning이 조용히 사라지지 않게 summary에 포함한다. | CLI exit code와 summary 정책을 보여준다. |
| 13:10–15:30 | 검증 Agent는 코드를 수정하지 않고 샘플과 테스트 결과를 읽어 누락 규칙을 찾는다. | 독립 리뷰 결과에서 테스트 한 건을 추가한다. |
| 15:30–18:00 | 품질 리포트를 JSON과 Markdown으로 저장하고 Memory에 데이터 이슈를 기록한다. | 리포트 diff와 재실행 동일성을 확인한다. |

## Codex 실습 프롬프트

```text
매출 데이터 정규화·검증을 독립 컴포넌트로 만들어라.

구분:
- 안전한 정규화: trim, currency 대문자, 명시된 타입 변환
- 자동 추정 금지: 서비스명 매칭, 통화 변환, 누락 금액 보간

품질 이슈 모델:
- code
- severity: error, warning, info
- row 또는 record key
- field
- observed
- expected
- evidence

규칙 최소 목록:
invalid_period, negative_amount, unknown_currency, unknown_metric,
duplicate_record, missing_service_id, inconsistent_service_name

CLI는 JSON과 Markdown 리포트를 만들고 오류 수에 따라 종료 코드를 반환해라.
별도 Verification Sub Agent가 규칙 누락과 과도한 자동 수정을 검토하게 해라.
```

## 수강생 실습 지시

1. 오류가 섞인 CSV로 품질 리포트를 만든다.
2. 안전한 정규화와 자동 추정 금지 목록을 문서화한다.
3. 이슈 코드별 단위 테스트를 작성한다.
4. 리포트를 두 번 생성해 결정론적 결과를 확인한다.

## Verification Gate

- [ ] 검증기가 원본 데이터를 임의로 보간하지 않는다.
- [ ] 각 이슈에 안정적인 code와 evidence가 있다.
- [ ] warning도 summary와 CI 출력에 보인다.
- [ ] 검증 Agent가 구현 파일을 수정하지 않는다.
- [ ] 리포트가 재실행 시 같은 입력에 같은 판정을 낸다.

## 자주 발생하는 문제와 복구

- **서비스명을 유사도 매칭으로 자동 수정**: 후보만 warning으로 제시하고 사람 승인 없이는 저장하지 않는다.
- **모든 문제를 error로 처리**: 데이터 사용 가능성에 따라 severity와 저장 정책을 분리한다.
- **리포트가 실행 시각 때문에 매번 전체 diff**: generatedAt을 meta로 분리하고 비교 가능한 본문 순서를 안정화한다.

## 체크포인트

- 권장 커밋: `feat: add revenue data quality verifier`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
