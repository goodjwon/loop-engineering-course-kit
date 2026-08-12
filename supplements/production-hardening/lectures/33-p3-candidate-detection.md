# 33. 특징주 후보 탐지 규칙과 경계값 테스트

- 구분: 프로젝트 3
- 권장 영상 길이: 18:00
- 시작 멘트: “후보 탐지 규칙을 설정 파일과 순수 함수로 만들고 임계값 바로 아래·같음·위 테스트를 고정하겠습니다.”
- 종료 멘트: “어떤 종목이 왜 후보가 되었는지 규칙과 수치로 재현할 수 있습니다.”

## 학습 목표

- 가격 변화율·거래량 배수 규칙을 순수 함수로 구현한다.
- 임계값 경계와 데이터 품질 예외를 테스트한다.
- 후보 결과에 triggeredRules와 관측값을 보존한다.

## 시작 상태

- MarketBar fixture Adapter 테스트가 통과해야 한다.
- 초기 임계값 예시를 PRD에 기록한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–1:50 | 탐지기는 “좋은 종목”을 고르는 것이 아니라 설정된 규칙을 충족한 레코드를 찾는다. | 입력, RuleConfig, CandidateResult를 보여준다. |
| 1:50–4:20 | price rule은 abs(changePct) 비교, volume rule은 avgVolume20이 양수일 때 ratio 비교다. 각 규칙의 inclusive 여부를 문서화한다. | 바로 아래·같음·위 예제를 만든다. |
| 4:20–7:05 | RuleConfig를 코드 상수 대신 명시적 설정으로 두고 rulesVersion을 생성한다. | 설정 파일과 결과 meta를 연결한다. |
| 7:05–9:50 | CandidateResult에 symbol, observed, triggeredRules, warnings, dataAsOf를 넣는다. 자연어 원인은 아직 생성하지 않는다. | fixture로 후보 JSON을 출력한다. |
| 9:50–12:20 | halted, avgVolume20=0, missing data는 규칙 통과 여부와 별도 warning 또는 excludedReason으로 둔다. | A1004 결과를 확인한다. |
| 12:20–15:10 | 경계값과 규칙 조합, 순서 안정성, 같은 입력 결정론을 parameterized test로 만든다. | 테스트 표를 실행한다. |
| 15:10–18:00 | 후보 CLI와 JSON 출력, run summary를 만들고 Verification Agent가 오탐·누락 위험을 검토한다. | 후보 수와 excluded 수를 기록한다. |

## Codex 실습 프롬프트

```text
특징주 candidate detector를 순수 도메인 로직으로 구현해라.

RuleConfig:
- absolute price change threshold
- volume ratio threshold
- inclusive comparison 여부
- rulesVersion

CandidateResult:
- symbol, name, date
- observed values
- triggeredRules with threshold and actual value
- warnings
- excludedReason when applicable
- source and dataAsOf

규칙:
- abs(changePct) >= threshold
- avgVolume20 > 0일 때 volume/avgVolume20 >= threshold
- halted 또는 필수 데이터 오류는 별도 처리
- 자연어 원인이나 추천 문장 생성 금지

테스트는 각 임계값의 아래, 같음, 위와 규칙 조합을 포함해라.
같은 입력은 같은 순서와 같은 결과를 생성해야 한다.
```

## 수강생 실습 지시

1. RuleConfig와 rulesVersion을 만든다.
2. CandidateResult와 excludedReason을 구현한다.
3. 경계값 parameterized test를 작성한다.
4. fixture 후보 JSON과 summary를 생성한다.

## Verification Gate

- [ ] 임계값과 같은 값의 포함 여부가 테스트로 고정되어 있다.
- [ ] 평균 거래량 0에서 나눗셈 오류가 없다.
- [ ] halted가 정상 후보와 구분된다.
- [ ] 결과에 triggeredRules와 실제 관측값이 있다.
- [ ] 자연어 원인·추천 문장이 생성되지 않는다.

## 자주 발생하는 문제와 복구

- **임계값이 코드 여러 곳에 중복**: RuleConfig를 단일 입력으로 만들고 UI·CLI도 같은 설정을 사용한다.
- **abs를 빼 하락 후보 누락**: 상승·하락 모두 찾는 현재 PRD라면 abs 사용을 테스트로 고정한다.
- **후보 결과가 매번 다른 순서**: date, severity, symbol 등 명시적 안정 정렬을 적용한다.

## 체크포인트

- 권장 커밋: `feat: add rule-based featured-stock detector`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
