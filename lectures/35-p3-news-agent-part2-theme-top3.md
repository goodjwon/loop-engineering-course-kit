# 35. Sub Agent 1 - 특징주 관련 뉴스 조사 에이전트 만들기 (2/2) & 당일 주요테마 Top3 정리하기

- 구분: 프로젝트 3 · 특징주 분석기
- 원본 재생시간: 12:26
- 원 과정 게시일/마지막 업데이트일: 2026-08-10
- 시작 멘트: “뉴스 Agent 2단계에서 근거를 종목별 호재 후보로 요약하고 전체 종목의 주요 테마 Top 3를 계산하겠습니다.”
- 종료 멘트: “사실과 해석을 분리한 종목별 요약과 근거 기반 주요 테마 Top 3 산출 규칙이 완성되었습니다.”

## 학습 목표

- 기사 근거에서 확인된 사실과 해석 후보를 분리한다.
- 종목별 특징 발생 이유 후보를 근거 ID에 연결한다.
- 전체 종목의 테마를 집계해 Top 3를 결정적으로 선정한다.

## 시작 상태

- 34강에서 relevant 또는 uncertain으로 분류된 evidence를 준비한다.
- 테마 사전과 새로운 테마 제안 규칙을 준비한다.
- 기사 수가 많아도 같은 원문의 재배포는 한 표로 계산한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–1:45 | 기사에서 확인된 사실과 모델 해석 후보를 별도 필드로 둔다. | analysis schema를 작성한다. |
| 1:45–4:15 | 호재 후보는 evidence_ids, confidence, uncertainty와 함께 생성한다. | 종목 3개를 요약한다. |
| 4:15–7:21 | 각 종목에 1개 이상의 theme candidate를 부여하되 근거 없는 태그는 금지한다. | theme mapping 규칙을 만든다. |
| 7:21–10:27 | 테마별 고유 종목 수·근거 수·평균 confidence를 집계한다. | Top 3 결정 규칙을 구현한다. |
| 10:27–12:26 | 동률·근거 부족·기타 테마를 검증하고 리포트에 연결한다. | 샘플 Top 3를 렌더링한다. |

## 핵심 설계 메모

- 테마 점수는 투자 점수가 아니라 당일 근거 분포 요약이다.
- 한 종목의 기사 수가 많다고 테마를 과도하게 지배하지 않도록 고유 종목 수를 우선한다.
- Top 3가 3개 미만이면 억지로 채우지 않는다.

## Codex 실습 프롬프트

```text
stock-news-research 2단계로 relevant evidence를 분석해라.

종목별 출력:
- confirmed_facts[] {text, evidence_ids}
- catalyst_candidates[] {text, evidence_ids, confidence, uncertainty}
- theme_candidates[] {theme, evidence_ids}
- unsupported_claims[]

테마 집계:
- 동일 원문 재배포는 한 근거로 계산
- 테마별 unique_symbols, evidence_count, average_confidence
- unique_symbols 우선, 그다음 evidence_count, theme 이름 순으로 결정적 정렬
- 근거 있는 테마만 최대 3개

매수·매도·목표가·상승 원인 확정 표현을 금지한다. 근거가 부족하면 “확인 가능한 근거 부족”으로 남겨라.
```

## 수강생 실습 지시

1. 사실과 해석 후보 스키마를 만든다.
2. 종목별 요약을 evidence_id에 연결한다.
3. 테마 집계 규칙을 구현한다.
4. Top 3와 근거를 리포트에 표시한다.

## Verification Gate

- [ ] confirmed fact와 catalyst candidate가 구분된다.
- [ ] 각 설명에 evidence_id가 있다.
- [ ] 재배포 기사가 중복 집계되지 않는다.
- [ ] 테마 Top 3가 결정적으로 계산된다.
- [ ] 근거 부족 시 억지 설명이나 테마를 만들지 않는다.

## 동작 확인 증거

- 필수 증거: 종목별 분석 JSON, 테마 집계표, Top 3 화면
- 강의 종료 시 성공 여부뿐 아니라 실행 명령, 변경 diff, 실패·경고를 함께 남긴다.

## 자주 발생하는 문제와 복구

- **기사 수가 많은 한 종목이 Top 3 독점**: 고유 종목 수를 우선 집계한다.
- **테마 이름이 매번 달라짐**: 테마 사전과 정규화 규칙을 사용한다.
- **해석을 사실처럼 표시**: confirmed_facts와 catalyst_candidates UI를 분리한다.

## 체크포인트

- 권장 커밋: `feat: add evidence-bound catalyst and theme analysis`
- 다음 강의 시작 전에 `git status`와 관련 검증을 다시 실행한다.

## 강사 메모

- “호재”는 강의 제목의 표현을 따르되 문서에서는 근거 기반 후보로 제한한다.
