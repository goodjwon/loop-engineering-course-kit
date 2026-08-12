# 32. 가격·거래량 입력 Adapter와 fixture 준비

- 구분: 프로젝트 3
- 권장 영상 길이: 16:00
- 시작 멘트: “시장 데이터 제공처에 종속되지 않도록 fixture와 live 입력을 같은 Adapter 계약으로 만들겠습니다.”
- 종료 멘트: “가격·거래량 데이터가 검증된 도메인 레코드로 들어오고 외부 장애가 분석 로직과 분리되었습니다.”

## 학습 목표

- MarketBar 입력 모델과 품질 규칙을 구현한다.
- CSV fixture Adapter와 선택적 live Adapter 경계를 만든다.
- 거래일·시간대·중복·누락을 검증한다.

## 시작 상태

- 31강 PRD와 featured-stocks fixture를 연다.
- 실제 데이터 공급자는 강의 기본 범위에서 사용하지 않아도 된다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–1:45 | 후보 탐지기는 데이터 출처를 몰라야 한다. Adapter가 raw 데이터를 MarketBar로 정규화한다. | Adapter 인터페이스와 도메인 모델을 보여준다. |
| 1:45–4:10 | date, symbol, name, close, changePct, volume, avgVolume20, halted, source를 검증한다. | fixture 각 열의 타입과 오류 조건을 작성한다. |
| 4:10–6:40 | FixtureAdapter를 구현하고 날짜·종목별 unique key로 중복을 막는다. | 같은 fixture 두 번 적재 테스트를 실행한다. |
| 6:40–9:10 | 거래량과 평균은 0 이상, close는 양수, changePct는 유한값이어야 한다. halted는 후보 탐지 전에 별도 상태로 처리한다. | 경계값 테스트를 추가한다. |
| 9:10–11:35 | 시간대와 거래일 기준을 meta에 둔다. 날짜 전용 값을 UTC로 변환해 하루 밀리지 않게 한다. | KST 기준일과 generatedAt을 비교한다. |
| 11:35–13:45 | LiveAdapter는 제공처별 인증·약관·필드 매핑을 data-sources.md에 등록한 뒤 선택적으로 구현한다. | 빈 인터페이스와 unsupported 상태를 보여준다. |
| 13:45–16:00 | Data Agent와 Verification Agent가 누락·중복·0 평균 처리 테스트를 검토한다. | 품질 리포트와 전체 테스트를 실행한다. |

## Codex 실습 프롬프트

```text
프로젝트 3의 market data input layer를 구현해라.

도메인 모델 MarketBar:
- date, symbol, name
- close > 0
- finite changePct
- volume >= 0
- avgVolume20 >= 0
- halted boolean
- source, fetchedAt, timezone

우선 FixtureAdapter로 fixtures/featured-stocks.csv를 읽어라.
- 날짜+symbol 중복 방지
- 행별 검증 이슈
- 같은 입력 재실행 idempotent
- 거래정지와 데이터 누락을 명시적 상태로 보존

LiveAdapter는 인터페이스와 문서만 먼저 만들고 특정 공급자 종속 코드는 선택 사항으로 둔다.
Data Agent가 필드·시간대·거래일 위험을 먼저 검토하고 테스트를 실행해라.
```

## 수강생 실습 지시

1. MarketBar 모델과 FixtureAdapter를 만든다.
2. 중복, close 0, 평균 거래량 0, halted 테스트를 추가한다.
3. source와 timezone meta를 확인한다.
4. live source 등록 템플릿을 data-sources.md에 남긴다.

## Verification Gate

- [ ] 후보 탐지 코드가 CSV 형식을 직접 읽지 않는다.
- [ ] 날짜+symbol 중복이 차단된다.
- [ ] 거래정지와 평균 거래량 0이 정상 후보처럼 처리되지 않는다.
- [ ] 날짜가 시간대 변환으로 바뀌지 않는다.
- [ ] fixture 테스트가 외부 네트워크 없이 통과한다.

## 자주 발생하는 문제와 복구

- **live API부터 구현해 진도 중단**: FixtureAdapter 완료 상태로 되돌리고 live는 확장 과제로 분리한다.
- **changePct를 close에서 다시 계산해 불일치**: source 값과 계산값의 정책을 문서화하고 한 기준만 사용한다.
- **평균 거래량 0으로 나눔**: 후보 규칙 전에 data-quality warning으로 분리한다.

## 체크포인트

- 권장 커밋: `feat: add market data source adapters`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
