# Release Notes — 2026-08-12 정합성 보정본

## 이번 배포의 기준

- 원 과정 게시일/마지막 업데이트일: 2026-08-10
- 본 키트 보정일: 2026-08-12
- 원본 항목 수: 47
- 시간 표기 강의: 46
- 상세 합계: 10:37:49
- 47강: 시간 미표기 이벤트 공지, 마감 시 삭제

## 주요 보정

- 15~46강을 실제 커리큘럼 흐름으로 전면 교체했습니다.
- 프로젝트 1에 GitHub Pages와 Codex Scheduled/Automation 전체 Loop를 복원했습니다.
- 프로젝트 2에 5개 전용 Agent, 매일 50개 Loop, gh 권한, 링크·폐업 Loop, Cloudflare Pages를 복원했습니다.
- 프로젝트 3에 상승률 상위 30개, 거래대금, 뉴스 Agent, 테마 Top 3, 이전 7일 확장을 복원했습니다.
- 프로젝트 4에 쿠팡 제외, 네 판매처 Agent, 일일 가격 Loop, G마켓·11번가 오류 수정을 복원했습니다.
- 47강에 임의 시간을 넣지 않으며 수료 체크리스트를 이벤트와 분리했습니다.
- 자체 manifest가 아니라 `source_curriculum.json`과 정확히 대조하는 validator로 교체했습니다.
- 기존 API/UI 분리·FastAPI·SQLite·E2E 자료는 `supplements/production-hardening`으로 보존했습니다.

## 시작 파일

1. `MASTER-GUIDE.md`
2. `03-lecture-map.md`
3. `ALL-LECTURE-SCRIPTS.md`
4. `verification_report.txt`
