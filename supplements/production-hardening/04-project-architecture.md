# 04. 공통 프로젝트 아키텍처

## 1. 폴더 구조

```text
loop-engineering-labs/
├─ AGENTS.md
├─ apps/
│  └─ web/                 # React + TypeScript UI
├─ services/
│  └─ api/                 # FastAPI, SQLite, REST API
├─ workers/                # 수집·분석·리포트 CLI
├─ fixtures/               # API 키 없이 쓰는 합성 데이터
├─ docs/
│  ├─ PRD.md
│  ├─ decisions.md
│  ├─ data-sources.md
│  ├─ memory/
│  └─ verification/
├─ scripts/
├─ .github/workflows/
├─ .env.example
└─ README.md
```

## 2. 요청 흐름

```text
Browser
  └─ /api/*
      └─ Vite development proxy
          └─ FastAPI http://127.0.0.1:8000
              ├─ SQLite
              ├─ fixture adapter
              └─ live-source adapter
```

브라우저 코드가 외부 API 키를 직접 사용하지 않게 합니다. 외부 API 호출, 캐시, 정규화는 API 또는 worker가 담당합니다.

## 3. 공통 API 규칙

성공 응답:

```json
{
  "data": {},
  "meta": {
    "source": "fixture",
    "generatedAt": "2026-08-12T00:00:00Z"
  }
}
```

오류 응답:

```json
{
  "error": {
    "code": "INVALID_PERIOD",
    "message": "period must use YYYY-MM format",
    "details": {}
  }
}
```

## 4. Adapter 규칙

모든 외부 데이터 소스는 동일한 인터페이스 뒤에 둡니다.

```python
class DataSourceAdapter(Protocol):
    def fetch(self, request: FetchRequest) -> list[RawRecord]: ...
    def normalize(self, records: list[RawRecord]) -> list[DomainRecord]: ...
```

- `FixtureAdapter`: 수강생 기본 모드
- `LiveAdapter`: API 키나 허용된 네트워크 소스 사용
- Adapter 실패는 도메인 로직과 분리해 기록

## 5. Memory 문서

- `docs/memory/project-state.md`: 현재 구현 상태와 다음 작업
- `docs/decisions.md`: 바꾸기 어려운 설계 결정
- `docs/data-sources.md`: 출처, 사용 조건, 필드 매핑
- `docs/known-issues.md`: 재현 조건, 우회책, 해결 상태

## 6. Verification 계층

1. 정적 검사: 포맷, 린트, 타입 검사
2. 단위 테스트: 정규화, 순위, 임계값, 가격 합산
3. API 테스트: 정상·빈 결과·잘못된 입력·외부 장애
4. UI 테스트: 핵심 사용자 흐름
5. 수동 스모크 테스트: 실제 브라우저와 fixture/live 전환
6. 데이터 검증: 출처, 시간대, 통화, 중복, 누락

## 7. 프로젝트별 공통 완료 조건

- `fixture`와 `live` 모드가 환경 변수로 분리된다.
- UI는 API의 출처와 최종 갱신 시각을 표시한다.
- 외부 데이터가 없어도 앱이 빈 상태 또는 오류 상태로 안전하게 동작한다.
- 데이터 수집 중복 실행이 중복 레코드를 만들지 않는다.
- 모든 자동화는 수동 실행 명령을 먼저 제공한다.
