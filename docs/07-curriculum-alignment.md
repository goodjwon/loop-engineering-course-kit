# 07. 커리큘럼 정합성 보정 보고서

## 보정 결과

- 원본 47개 항목의 제목·섹션·시간을 `source_curriculum.json`에 고정했습니다.
- 1~46강 상세 합계를 **38,269초 = 10:37:49**로 검증합니다.
- 47강은 `duration=null`, `event_only=true`, `remove_when_closed=true`입니다.
- 15~46강을 원본 흐름에 맞게 전면 재작성했습니다.
- 기존 프로덕션 하드닝 자료는 삭제하지 않고 `supplements/production-hardening/`으로 이동했습니다.

## 핵심 수정

1. 프로젝트 1에 GitHub Pages, Codex Scheduled/Automation, Memory, Verification, 실행 내역 확인을 복원했습니다.
2. 프로젝트 2에 비상장 기업 조사, 매출 조사, 자료 검수 Agent, 매일 50개 Loop, gh 권한, 원격 동기화, 링크·폐업 검수, Cloudflare Pages를 복원했습니다.
3. 프로젝트 3에 상승률 상위 30개, 거래대금, 뉴스 Agent 1/2, 테마 Top 3, 당일→7일 확장을 복원했습니다.
4. 프로젝트 4에 쿠팡 제외, 올리브영·마켓컬리·G마켓·11번가 Agent, 일일 가격 Loop, G마켓·11번가 오류 수정을 복원했습니다.
5. React/FastAPI/SQLite를 본편 필수 구조에서 선택형 심화로 이동했습니다.

## 제품명·날짜 주석

- 강의 4~5의 원 제목은 `Codex App 설치하기`로 유지합니다.
- 현재 앱 UI에서 ChatGPT 데스크톱 앱 안의 Codex로 표시될 수 있어 촬영 시 최신 화면을 주석으로 설명합니다.
- 커리큘럼의 Windows 표기는 2026-03-05이고 공식 OpenAI 발표 페이지는 2026-03-04 업데이트로 표시됩니다. 시간대 차이로 단정하지 않고 두 날짜를 병기합니다.

## 검증 방식

`course_manifest.json`을 자기 자신과 비교하지 않고 `source_curriculum.json`과 다음 항목을 대조합니다.

- 강의 번호, 섹션, 제목, 시간
- 47강 null 시간과 이벤트 상태
- 강의별 파일 존재와 필수 섹션
- 핵심 키워드
- fixture 형식과 프로젝트별 최소 데이터
- 상대 링크와 스크립트 구문
