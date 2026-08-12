# 마스터 가이드

## 1. Loop Engineering 과정 기준

| 항목 | 값 |
|---|---|
| 원 과정 게시일 | 2026-08-10 |
| 원 과정 마지막 업데이트일 | 2026-08-10 |
| 제작 키트 보정일 | 2026-08-12 |
| 전체 항목 | 47개 |
| 시간 표기 강의 | 46개 |
| 상세 시간 합계 | 10:37:49 |
| 플랫폼 표시 | 10시간 37분 |
| 이벤트 종료 후 | 46개 항목 |

47강에는 임의 시간을 부여하지 않습니다. 원본의 수료 이벤트와 별개인 수료 체크리스트는 `supplements/course-completion-checklist.md`에 둡니다.

## 2. 본편의 반복 구조

```text
문제·완성 기준 정의
→ 최소 초안 구현
→ 프로젝트 전용 Sub Agent 생성
→ fixture 리허설
→ Codex Automation/Scheduled Loop 설정
→ 실행 내역과 diff 확인
→ Verification 통과
→ Memory에 재사용 교훈 기록
→ Git commit/push 또는 PR
→ 정적 사이트 재배포 확인
→ 오탐·수집 오류를 다음 Loop에서 수정
```

## 3. 강의 제작 순서

1. `03-lecture-map.md`에서 원 제목과 시간을 확인합니다.
2. 해당 `lectures/NN-*.md`의 시작 상태를 만듭니다.
3. 강의 시작에 완성 화면 또는 직전 Loop 결과를 먼저 보여줍니다.
4. Codex 프롬프트를 실행하기 전 수정 범위·권한·중단 조건을 소리 내어 확인합니다.
5. 성공 장면뿐 아니라 실패 fixture, 검증 명령, Git diff를 촬영합니다.
6. 원격 쓰기·Pages 설정·계정 권한은 강사가 직접 대상과 범위를 확인합니다.
7. 강의 종료 태그 또는 커밋을 만들고 다음 강의 시작 상태를 검증합니다.

## 4. 프로젝트별 핵심 경로

| 프로젝트 | 초안 | Loop | 실행 확인·수정 | 배포 |
|---|---|---|---|---|
| 공시 캘린더 | 정적 캘린더 + JSON | 공시 갱신 Automation | 신규 일정·커밋·Pages 확인 | GitHub Pages |
| 스타트업랭크 | 정적 매출 순위 | 신규 기업 50개 / 링크·폐업 검수 | gh 권한·정책 완화·원격 동기화 | Cloudflare Pages |
| 특징주 분석기 | 일일 리포트 | 상위 30개 / 뉴스·테마 Top 3 | 뉴스 범위 당일→7일 | 정적 리포트 |
| 최저가 검색기 | 가격 비교·이력 | 판매처별 일일 갱신 | G마켓·11번가 오류 수정 | 연재 진행중 |

## 5. 권한과 안전

- 읽기 명령부터 실행합니다: `git status`, `git diff`, `gh auth status`, `gh repo view`.
- 네트워크, 원격 push, PR 생성, 계정 연결은 별도 쓰기 단계로 분리합니다.
- Automation이 대화형 승인·로그인을 기다리지 않도록 사전 진단합니다.
- main 직접 push가 필요하지 않으면 전용 브랜치와 PR을 사용합니다.
- 비밀값은 `.env`와 런타임 설정을 사용하며 프롬프트·로그·영상·Git에 남기지 않습니다.

## 6. 녹화 전 필수 검증

```bash
python3 scripts/validate-course-kit.py
./scripts/check-env.sh --stage full
```

- 원 제목·시간·파일 경로 일치
- 1~46강 합계 38,269초
- 47강 `duration=null`
- 필수 키워드와 대본 섹션
- JSON/CSV/HTML fixture
- 상대 링크와 스크립트 구문
- starter repo 부트스트랩

## 7. 심화 자료

`supplements/production-hardening/`에는 기존 API/UI 분리, FastAPI, SQLite, E2E, retry, evidence store 자료가 보존되어 있습니다. 이 자료는 본편 47개 항목에 포함되지 않으며 선택형 심화로만 사용합니다.
