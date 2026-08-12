# 16. OpenDART/fixture 수집 Sub Agent와 공시 API 구현

- 구분: 프로젝트 1
- 권장 영상 길이: 14:00
- 시작 멘트: “fixture로 재현되는 수집기와 API를 먼저 만들고, 실제 OpenDART는 같은 Adapter 뒤에 연결하겠습니다.”
- 종료 멘트: “네트워크가 없어도 공시 API가 동작하고, live 모드는 비밀키를 서버에만 보관합니다.”

## 학습 목표

- fixture와 live 데이터 소스를 Adapter로 분리한다.
- 공시 날짜 범위·검색·필터 API를 구현한다.
- 외부 오류와 중복·정정 공시를 안전하게 처리한다.

## 시작 상태

- 15강 커밋에서 시작하고 `.env.example`에 키 이름만 있는지 확인한다.
- Python 가상환경을 활성화한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–1:30 | 이번 수직 슬라이스는 fixture 파일을 API로 반환하는 것까지다. 실제 API보다 먼저 계약과 오류 모델을 고정한다. | 구현 계획과 수정 예상 파일을 Codex에 요청한다. |
| 1:30–4:20 | 데이터 Agent는 fixture와 OpenDART 필드 매핑을 읽기 전용으로 정리하고, API Agent는 엔드포인트와 오류 코드를 제안한다. | 두 Sub Agent 결과를 메인 Agent가 통합한다. |
| 4:20–7:25 | FastAPI 앱, 도메인 모델, FixtureAdapter, 날짜 범위 필터를 구현한다. UI는 아직 만들지 않는다. | 변경 파일과 핵심 타입을 diff로 검토한다. |
| 7:25–9:45 | 회사명 검색, 공시 유형, status 필터를 추가한다. from과 to는 양 끝 날짜를 포함하도록 테스트로 고정한다. | API 테스트를 먼저 실패시키고 구현 후 통과시킨다. |
| 9:45–11:50 | LiveAdapter는 키가 있을 때만 활성화하고 OpenDART 응답을 도메인 모델로 정규화한다. 외부 오류는 명시적 코드로 변환한다. | `.env` 미커밋과 키가 응답·로그에 없는지 확인한다. |
| 11:50–14:00 | 중복·정정 공시 정책과 빈 결과를 테스트하고 OpenAPI 문서에서 직접 호출한다. | pytest와 `/docs` 스모크 테스트 결과를 기록한다. |

## Codex 실습 프롬프트

```text
프로젝트 1 PRD의 첫 수직 슬라이스를 구현해라.

우선순위:
1. services/api에 FastAPI 기본 앱
2. DisclosureEvent 도메인 모델
3. fixtures/disclosures.json을 읽는 FixtureAdapter
4. GET /api/disclosures의 from, to, query, type, status 필터
5. 정상, 빈 결과, 잘못된 날짜, source failure 오류 모델
6. 단위·API 테스트

그 다음에만 OpenDART LiveAdapter의 인터페이스와 최소 구현을 추가해라.
- OPEN_DART_API_KEY는 서버 환경 변수에서만 읽는다.
- DATA_MODE=live일 때만 네트워크를 사용한다.
- 키와 원 응답 전체를 로그에 남기지 않는다.
- 외부 장애가 fixture 테스트를 깨뜨리지 않게 한다.

데이터 매핑과 API 계약을 각각 Sub Agent로 먼저 검토하고, 메인 Agent가 통합해라.
모든 관련 테스트와 전체 검증을 실행해라.
```

## 수강생 실습 지시

1. FixtureAdapter를 먼저 구현해 API 응답을 확인한다.
2. 날짜 경계와 검색 필터 테스트를 추가한다.
3. LiveAdapter를 선택적 모드로 연결한다.
4. OpenAPI 화면에서 정상·빈 결과·잘못된 날짜를 직접 호출한다.

## Verification Gate

- [ ] fixture 모드가 네트워크 없이 통과한다.
- [ ] from과 to 날짜가 포함 범위로 동작한다.
- [ ] 미래 expected 항목이 filed로 변환되지 않는다.
- [ ] API 키가 Git diff, 브라우저 응답, 로그에 없다.
- [ ] 외부 실패가 정의된 오류 응답으로 변환된다.

## 자주 발생하는 문제와 복구

- **OpenDART 호출 실패로 전체 테스트 실패**: live 테스트를 명시적 opt-in으로 분리하고 fixture 테스트를 기본으로 둔다.
- **날짜 문자열 비교 버그**: 파싱된 date 타입으로 변환한 뒤 비교한다.
- **정정 공시 중복**: 원본 접수번호와 정정 접수번호 정책을 문서화하고 idempotent key를 만든다.

## 체크포인트

- 권장 커밋: `feat: add disclosure source adapters and API`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
