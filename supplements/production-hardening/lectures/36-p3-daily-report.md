# 36. 일일 분석 리포트 JSON·Markdown·HTML 생성

- 구분: 프로젝트 3
- 권장 영상 길이: 18:00
- 시작 멘트: “검증된 후보와 근거를 사람이 읽는 일일 리포트와 기계가 읽는 JSON으로 동시에 출력하겠습니다.”
- 종료 멘트: “동일한 분석 데이터에서 JSON, Markdown, HTML 리포트가 재현 가능하게 생성됩니다.”

## 학습 목표

- 정규화된 ReportModel을 단일 진실 원천으로 만든다.
- JSON·Markdown·HTML 렌더러를 분리한다.
- 출처·기준시각·불확실성·면책문구를 모든 형식에 보존한다.

## 시작 상태

- 35강 분석 JSON과 검증 리포트가 통과해야 한다.
- `templates/REPORT.md`를 열어 섹션 구조를 확인한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:05 | 리포트 생성은 LLM 자유 글쓰기 단계가 아니라 검증된 ReportModel을 여러 형식으로 렌더링하는 단계다. | ReportModel → JSON/Markdown/HTML 흐름을 보여준다. |
| 2:05–4:30 | ReportModel에 거래일, 생성시각, 데이터 기준시각, 후보 목록, claims, evidence, caveats, run summary를 둔다. | 스키마와 fixture 결과를 맞춘다. |
| 4:30–7:15 | 후보별로 탐지 사실, 관련 근거, 대안 설명, Evidence Score, 데이터 한계를 같은 순서로 배치한다. | 샘플 Markdown 목차를 생성한다. |
| 7:15–9:50 | citation은 footnote 또는 출처 표로 렌더링하고 URL·발행시각·source를 잃지 않는다. HTML에서도 외부 링크에 안전한 속성을 사용한다. | Markdown과 HTML 출처 표시를 비교한다. |
| 9:50–12:10 | 금지 문구, 빈 후보일, partial failure, 낮은 Evidence Score를 화면에서 숨기지 않는다. 후보가 없으면 정상 리포트를 만든다. | 후보 0건과 뉴스 소스 실패 리포트를 렌더링한다. |
| 12:10–14:35 | 파일명과 디렉터리는 거래일·runId로 결정하고 현재 시각만 달라져 전체 본문이 흔들리지 않게 한다. | 같은 입력을 두 번 렌더링해 diff를 확인한다. |
| 14:35–16:20 | HTML은 인라인 스크립트 없이 정적 출력하고 사용자 입력을 escape한다. 스타일은 읽기성과 인쇄를 우선한다. | 악성 제목 fixture의 escape 테스트를 실행한다. |
| 16:20–18:00 | schema test, snapshot test, 링크 완전성 검사를 통과시키고 샘플 리포트를 artifacts에 남긴다. | 세 형식과 검증 결과를 나란히 보여준다. |

## Codex 실습 프롬프트

```text
프로젝트 3의 일일 리포트 생성기를 구현해라.

단일 ReportModel 필드:
- reportDate
- generatedAt
- dataAsOf
- runId
- candidates[]
- claims[] with evidenceIds
- evidence[] with source, url, publishedAt
- caveats[]
- sourceFailures[]
- runSummary
- disclaimer

출력:
- artifacts/<reportDate>/<runId>/report.json
- report.md
- report.html

규칙:
- 세 형식은 같은 ReportModel에서 생성한다.
- 후보 0건도 정상 리포트다.
- 근거 부족과 source partial failure를 숨기지 않는다.
- 모든 claim의 citation을 렌더링한다.
- HTML 사용자 콘텐츠 escape, 인라인 JavaScript 금지
- 목표가, 매수·매도, 확정 원인, 미래 전망 표현 금지
- 동일 입력의 본문 순서와 내용은 결정론적이어야 한다.

schema, snapshot, XSS escape, citation completeness 테스트를 작성해라.
```

## 수강생 실습 지시

1. ReportModel 스키마를 구현한다.
2. 정상·후보 없음·partial failure 세 fixture를 렌더링한다.
3. 세 형식에서 같은 claim과 출처 수를 검증한다.
4. HTML escape와 금지문구 테스트를 실행한다.

## Verification Gate

- [ ] JSON·Markdown·HTML이 한 ReportModel에서 생성된다.
- [ ] 모든 claim의 출처가 각 형식에서 확인된다.
- [ ] 후보 0건이 실행 실패로 오인되지 않는다.
- [ ] HTML이 사용자 제공 문자열을 escape한다.
- [ ] 동일 입력 재실행의 본문 diff가 안정적이다.

## 자주 발생하는 문제와 복구

- **형식마다 별도 분석 문장을 생성**: 분석은 ReportModel 생성 전 끝내고 렌더러는 표현만 담당하게 한다.
- **빈 후보일에 파일을 만들지 않음**: “특징주 없음”과 데이터 수집 실패를 구분한 정상 리포트를 생성한다.
- **HTML에 원문 제목 삽입으로 XSS 위험**: 템플릿 자동 escape를 활성화하고 악성 fixture 회귀 테스트를 둔다.

## 체크포인트

- 권장 커밋: `feat: generate sourced daily stock reports`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
