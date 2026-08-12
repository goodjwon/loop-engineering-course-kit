# 20. API/UI 분리 저장소와 데이터 계약 구성

- 구분: 프로젝트 2
- 권장 영상 길이: 18:00
- 시작 멘트: “프로젝트 2부터는 UI와 API를 독립 실행하면서도 계약과 검증 명령은 한 저장소에서 관리하겠습니다.”
- 종료 멘트: “React UI, FastAPI, worker, fixture, 문서가 분리된 공통 골격이 준비되었습니다.”

## 학습 목표

- 공통 폴더 구조를 실제 저장소에 생성한다.
- UI 프록시와 API 계약 경계를 설정한다.
- AGENTS.md와 디렉터리별 지침으로 Agent 수정 범위를 통제한다.

## 시작 상태

- 19강 PRD와 clean Git 상태를 확인한다.
- Node와 Python 환경 점검이 통과해야 한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:05 | 폴더 분리는 보기 좋게 만드는 일이 아니라 소유 책임과 비밀정보 경계를 만드는 일이다. | apps/web, services/api, workers, fixtures, docs 구조를 보여준다. |
| 2:05–4:50 | 오케스트레이터에게 전체 골격을 한 번에 구현시키지 않고, 계획과 파일 목록을 먼저 요청한다. | 수정 예상 파일을 검토하고 과도한 의존성을 제거한다. |
| 4:50–7:35 | React + TypeScript + Vite 앱과 FastAPI 앱을 각각 생성한다. API는 `/health`만, UI는 상태 확인 화면만 만든다. | 두 서버를 별도 터미널에서 실행한다. |
| 7:35–10:05 | Vite `/api` 프록시로 브라우저가 FastAPI health를 호출하게 한다. CORS로 직접 연결하는 구조와 차이를 설명한다. | 네트워크 탭에서 같은 UI origin의 `/api/health`를 확인한다. |
| 10:05–12:45 | 공통 오류 응답과 meta의 source, generatedAt 형식을 문서와 타입에 고정한다. | API JSON과 TypeScript 타입을 나란히 본다. |
| 12:45–15:10 | 루트 AGENTS.md와 API/UI 디렉터리 지침을 계층화한다. UI Agent가 API 파일을 바꾸지 못하게 한다. | 각 디렉터리의 AGENTS.override 또는 AGENTS.md 예시를 검토한다. |
| 15:10–18:00 | 초기 smoke test, lint, build를 실행하고 baseline 커밋을 만든다. | 두 서버 종료와 깨끗한 Git 상태까지 보여준다. |

## Codex 실습 프롬프트

```text
프로젝트 2의 저장소 골격을 가장 작은 상태로 구성해라.

구조:
- apps/web: React + TypeScript + Vite
- services/api: FastAPI
- workers
- fixtures
- docs
- scripts

첫 완료 조건:
- API GET /health가 data.status=ok를 반환
- UI가 `/api/health`를 Vite proxy로 호출해 연결 상태를 표시
- loading, success, error 상태
- UI와 API가 별도 프로세스로 실행
- 공통 응답 envelope 문서화
- 루트와 디렉터리별 Agent 지침

먼저 계획, 명령, 신규 의존성, 수정 파일을 제시해라.
프로젝트 2 기능은 아직 구현하지 마라.
완료 후 lint, test, build와 API 테스트를 실행해라.
```

## 수강생 실습 지시

1. 공통 폴더 구조와 최소 앱을 생성한다.
2. 터미널 A에서 UI, 터미널 B에서 API를 실행한다.
3. 브라우저에서 `/api/health` 호출을 확인한다.
4. 디렉터리별 Agent 지침과 baseline 검증을 커밋한다.

## Verification Gate

- [ ] UI와 API가 독립 프로세스로 실행된다.
- [ ] 브라우저는 API의 실제 포트를 직접 하드코딩하지 않는다.
- [ ] API key나 `.env` 값이 UI 번들에 없다.
- [ ] 각 디렉터리의 Agent가 수정할 범위가 문서화되어 있다.
- [ ] 빈 기능 상태에서 전체 검증이 통과한다.

## 자주 발생하는 문제와 복구

- **CORS 설정부터 추가함**: 프록시 경로가 정상인지 먼저 확인하고 브라우저 직접 API 호출을 제거한다.
- **전체 프로젝트를 한 번에 생성해 diff가 큼**: health 수직 슬라이스만 남기고 매출 기능 커밋을 다음 강의로 분리한다.
- **패키지 버전 충돌**: Node LTS와 Python 가상환경을 확인하고 lockfile을 커밋한다.

## 체크포인트

- 권장 커밋: `chore: scaffold separated web and API apps`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
