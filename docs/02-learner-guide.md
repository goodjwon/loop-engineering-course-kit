# 02. 수강생 실습 지침

## 1. 강의를 따라가는 방법

각 강의에서 먼저 영상을 멈추고 “완료 조건”을 읽습니다. 그다음 제공된 프롬프트를 그대로 입력하되, Agent가 제안한 계획을 확인한 후 실행합니다. 결과가 다르더라도 코드를 무작정 복사하지 말고 검증 실패 메시지를 다음 프롬프트의 입력으로 사용합니다.

## 2. 기본 터미널 두 개

- 터미널 A: UI 개발 서버
- 터미널 B: API 서버, 테스트, Git 명령

Windows에서는 PowerShell 또는 Git Bash 중 하나를 일관되게 사용합니다. 명령이 다를 때는 각 강의의 Windows/macOS 구분을 따릅니다.

## 3. 브랜치 규칙

- 기능: `feat/<짧은-설명>`
- 수정: `fix/<짧은-설명>`
- 문서: `docs/<짧은-설명>`
- 자동화: `automation/<짧은-설명>`

`main`에서 직접 작업하지 않습니다. 한 브랜치에는 한 가지 완료 조건만 담습니다.

## 4. 커밋 규칙

- `feat: add disclosure calendar API`
- `fix: handle empty revenue periods`
- `test: cover featured-stock threshold boundaries`
- `docs: record price source constraints`

커밋 전에 `scripts/verify.ps1` 또는 `scripts/verify.sh`를 실행합니다.

## 5. 환경 기준

- Node.js는 최신 Current보다 LTS 계열을 사용합니다.
- Python은 프로젝트별 가상환경 `.venv`를 사용합니다.
- API 키는 `.env`에 저장하고 `.env.example`에는 키 이름만 적습니다.
- 강의는 API 키 없이 fixture 모드로 끝까지 진행할 수 있어야 합니다.

## 6. 질문을 만드는 방법

좋지 않은 요청:

> 안 돼요. 고쳐줘.

좋은 요청:

> `GET /api/revenue/ranking?period=2026-07` 호출 시 500이 발생한다. 아래 로그와 현재 테스트 결과를 분석하고, 원인을 먼저 설명한 뒤 최소 변경으로 수정해라. 수정 후 관련 테스트와 전체 검증을 실행하고 변경 파일을 요약해라.

## 7. 완료 전 자기 점검

- 내가 원하는 화면이 아니라 수용 기준을 Agent에 전달했는가?
- Agent가 바꿀 파일 범위를 제한했는가?
- 실제 API가 없어도 fixture로 재현되는가?
- 실패 상태를 테스트했는가?
- 생성된 설명에 근거 링크나 원본 데이터가 있는가?
- PR에 검증 명령과 결과를 남겼는가?
