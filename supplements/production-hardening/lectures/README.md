# 강의별 제작 스크립트 인덱스

각 파일은 시작 멘트, 학습 목표, 분 단위 진행 대본, 복사용 Codex 프롬프트, 수강생 실습, Verification Gate, 실패 복구, 커밋 체크포인트로 구성됩니다.

## 섹션 1 — Loop Engineering

- [1. 루프 엔지니어링이란: Automation, Sub Agent, Memory, Verification](01-loop-engineering-core.md) — 11:34
- [2. 루프 엔지니어링 구현 방법: 문제정의, Sub Agent, Loop 생성, Loop 수정](02-implement-loop-engineering.md) — 13:53

## 섹션 2 — 개발환경

- [3. 프로젝트 진행을 위한 바이브코딩 개발 환경 구성 안내](03-development-environment-overview.md) — 03:46
- [4. Codex App 설치하기 (Mac 환경)](04-install-codex-macos.md) — 07:29
- [5. Codex App 설치하기 (Windows 환경)](05-install-codex-windows.md) — 05:06
- [6. NodeJS 설치하기 (Windows 환경)](06-install-node-windows.md) — 02:05
- [7. NodeJS 설치하기 (Mac 환경)](07-install-node-macos.md) — 01:49
- [8. 내 컴퓨터에 Python 설치하기 (Windows 환경)](08-install-python-windows.md) — 03:06

## 섹션 3 — Git & GitHub

- [9. Codex가 Git/GitHub를 활용하기 위한 사전 구성과 PR 기반 관리의 장점](09-git-github-pr-workflow.md) — 19:41
- [10. Git, Git Bash 설치](10-install-git-git-bash.md) — 06:23
- [11. GitHub 회원가입](11-create-github-account.md) — 01:40
- [12. GitHub CLI 개요와 설치 필요성](12-github-cli-overview.md) — 03:11
- [13. GitHub CLI 설치 (Windows 환경)](13-install-github-cli-windows.md) — 02:41
- [14. GitHub CLI 설치 (Mac 환경)](14-install-github-cli-macos.md) — 03:30

## 프로젝트 1 — 공시 캘린더

- [15. 공시 캘린더 요구사항·완성 화면·데이터 계약 정의](15-p1-requirements-data-contract.md) — 10:00
- [16. OpenDART/fixture 수집 Sub Agent와 공시 API 구현](16-p1-collector-api.md) — 14:00
- [17. 월간 캘린더 UI, 검색, 유형 필터 구현](17-p1-calendar-ui.md) — 14:00
- [18. 공시 데이터 검증 루프, 예외 처리, 첫 Pull Request](18-p1-verification-pr.md) — 10:00

## 프로젝트 2 — 매출 대시보드

- [19. 매출 대시보드 문제 정의와 매출 지표의 의미 고정](19-p2-metric-definition.md) — 16:00
- [20. API/UI 분리 저장소와 데이터 계약 구성](20-p2-repository-contract.md) — 18:00
- [21. 합성 매출 데이터와 CSV Import 파이프라인](21-p2-csv-import.md) — 18:00
- [22. 기간별 매출 순위·추세 API 구현](22-p2-ranking-api.md) — 20:00
- [23. 데이터 정규화·검증 Sub Agent 만들기](23-p2-normalization-agent.md) — 18:00
- [24. 순위, 증감률, 동률 처리 로직 구현](24-p2-ranking-domain-logic.md) — 18:00
- [25. 대시보드 레이아웃과 상태 모델 구현](25-p2-dashboard-shell.md) — 20:00
- [26. 순위표, 추세 차트, 검색·필터 구현](26-p2-table-chart-filters.md) — 20:00
- [27. 기간·서비스·세그먼트 비교 기능 구현](27-p2-comparison.md) — 18:00
- [28. 필터 Memory와 공유 가능한 URL 상태](28-p2-filter-memory-url.md) — 18:00
- [29. 테스트 Agent와 Verification Loop 구축](29-p2-ci-verification.md) — 18:00
- [30. 데이터 갱신 Automation, 배포 준비, PR 리뷰](30-p2-automation-pr.md) — 19:00

## 프로젝트 3 — 특징주 분석기

- [31. 특징주 정의, 분석 범위, 금융 안전장치 설정](31-p3-scope-guardrails.md) — 15:00
- [32. 가격·거래량 입력 Adapter와 fixture 준비](32-p3-market-data-adapter.md) — 16:00
- [33. 특징주 후보 탐지 규칙과 경계값 테스트](33-p3-candidate-detection.md) — 18:00
- [34. 공시·뉴스 근거 수집 Agent와 출처 모델](34-p3-evidence-collector.md) — 18:00
- [35. 분석 Sub Agent와 Evidence Score 구현](35-p3-analysis-subagents.md) — 18:00
- [36. 일일 분석 리포트 JSON·Markdown·HTML 생성](36-p3-daily-report.md) — 18:00
- [37. 매일 실행되는 자동화와 보존 정책 구성](37-p3-daily-automation.md) — 16:00
- [38. 환각 방지 Verification Loop와 최종 PR](38-p3-verification-pr.md) — 16:00

## 프로젝트 4 — 최저가 검색기

- [39. 최저가 검색기 요구사항과 합법적 수집 경계](39-p4-scope-legal-boundary.md) — 18:00
- [40. 상품·판매처·가격이력 데이터 모델 구현](40-p4-data-model.md) — 18:00
- [41. 판매처 Adapter와 Mock 수집기 만들기](41-p4-seller-adapter.md) — 20:00
- [42. 총비용 정규화와 최저가 비교 API](42-p4-total-price-api.md) — 18:00
- [43. 판매처 비교 UI와 가격이력 차트](43-p4-comparison-ui.md) — 18:00
- [44. 스케줄링·재시도·멱등성·관측성 구현](44-p4-scheduling-observability.md) — 18:00
- [45. 가격 알림과 상품별 Memory 만들기](45-p4-alerts-memory.md) — 18:00
- [46. E2E·보안·최종 Verification Loop와 PR](46-p4-e2e-security-pr.md) — 18:00

## 마무리

- [47. 과정 마무리와 수강평 이벤트 안내](47-course-wrap-up.md) — 2:00
