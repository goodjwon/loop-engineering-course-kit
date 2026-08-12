# 34. 공시·뉴스 근거 수집 Agent와 출처 모델

- 구분: 프로젝트 3
- 권장 영상 길이: 18:00
- 시작 멘트: “후보마다 관련 공시와 기사를 모으되, 출처와 시간 범위를 보존하고 인과를 만들지 않는 Evidence 계층을 구현하겠습니다.”
- 종료 멘트: “후보와 연결된 근거가 출처·시각·관련성 규칙과 함께 저장됩니다.”

## 학습 목표

- Evidence 모델과 수집 시간창을 정의한다.
- fixture EvidenceAdapter와 선택적 live Adapter를 구현한다.
- 중복·출처 누락·미래 시각 근거를 검증한다.

## 시작 상태

- 33강 후보 JSON과 `fixtures/stock-evidence.json`을 준비한다.
- OpenDART Adapter를 재사용할 수 있는지 검토한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:00 | Evidence는 원인을 뜻하지 않는다. 후보 종목과 시간상 관련된 공시·기사·회사 발표를 구조화한 레코드다. | Candidate와 Evidence의 관계를 그린다. |
| 2:00–4:25 | Evidence 모델에 kind, title, publishedAt, source, url, symbol, excerpt 또는 summary, fetchedAt을 둔다. 원문 전체 저장은 권한에 따라 제한한다. | fixture 필드와 data-sources.md를 연결한다. |
| 4:25–7:05 | 수집 시간창을 후보일 전후로 명시하고 미래 시각이나 잘못된 timezone을 거부한다. | 시간창 경계 테스트를 만든다. |
| 7:05–9:40 | FixtureEvidenceAdapter를 구현하고 후보별로 근거를 연결한다. URL과 source가 없으면 분석 입력에서 제외한다. | A1001, A1002, 근거 없음 후보를 확인한다. |
| 9:40–12:20 | 공시와 뉴스 Adapter를 분리해 한 소스 실패가 다른 소스를 지우지 않게 한다. OpenDART 재사용은 공시 kind에만 적용한다. | partial failure summary를 보여준다. |
| 12:20–14:55 | 중복 URL 또는 동일 source ID를 제거하되 서로 다른 정정 공시는 보존한다. | 중복 fixture 테스트를 실행한다. |
| 14:55–18:00 | Evidence Agent는 후보별 관련성 요약만 반환하고 인과 문장을 생성하지 않는다. Verification Agent가 출처·시간·중복을 검토한다. | 구조화 JSON과 품질 리포트를 기록한다. |

## Codex 실습 프롬프트

```text
프로젝트 3의 Evidence 수집 계층을 구현해라.

Evidence 필드:
- evidenceId
- symbol
- kind: disclosure, news, company_statement
- title
- publishedAt with timezone
- source
- url
- short summary only when permitted
- fetchedAt

규칙:
- Evidence는 원인 판정이 아니다.
- 후보 날짜 기준 수집 time window를 설정으로 둔다.
- source와 url 없는 항목은 분석 근거로 사용하지 않는다.
- 미래 publishedAt, 잘못된 timezone, 중복 URL을 검증한다.
- 소스별 partial failure를 보존한다.
- 원문 전체를 저장하지 않는다.

우선 fixtures/stock-evidence.json Adapter를 구현해라.
OpenDART 공시 Adapter 재사용 가능성을 검토하되 뉴스 live source는 선택 사항으로 둔다.
테스트와 품질 리포트를 생성해라.
```

## 수강생 실습 지시

1. Evidence 모델과 FixtureAdapter를 구현한다.
2. 시간창과 timezone 경계 테스트를 만든다.
3. 공시·뉴스 partial failure를 시뮬레이션한다.
4. 근거 없는 후보가 빈 evidence 목록과 경고를 갖는지 확인한다.

## Verification Gate

- [ ] Evidence가 인과 원인으로 저장되지 않는다.
- [ ] 모든 사용 근거에 source, url, publishedAt이 있다.
- [ ] 한 소스 실패가 다른 소스 결과를 삭제하지 않는다.
- [ ] 중복 URL이 제거되고 정정 공시는 정책에 따라 보존된다.
- [ ] 허용되지 않은 원문 전체를 저장하지 않는다.

## 자주 발생하는 문제와 복구

- **기사 제목만으로 원인 요약 생성**: Evidence 계층에서는 구조화와 관련성만 다루고 분석 문장 생성을 다음 강의로 미룬다.
- **timezone 없는 시각 수용**: source 기본 timezone을 명시하거나 검증 오류로 처리한다.
- **뉴스 API가 없어 진행 중단**: fixture Adapter로 완료하고 live source를 인터페이스 확장 과제로 둔다.

## 체크포인트

- 권장 커밋: `feat: add sourced evidence collection layer`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
