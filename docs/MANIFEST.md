# 배포 파일 매니페스트

정합성 보정일: 2026-08-12

## 검증 결과

- 강의 파일: 47개 (시간 표기 46개, 47번은 이벤트 공지)
- 상세 시간 합계: 10:37:49 (38,269초)
- 강의 맵-대본 시간 일치: 통과
- JSON·CSV·HTML fixture 형식 검사: 통과
- project-3 top30 30행·내림차순·거래대금 검사: 통과
- project-4 네 판매처·final_price 계산 검사: 통과
- 상대 Markdown 링크 검사: 통과 (supplements 제외)

## 구성 요약

- 강의 대본: `lectures/` 47개 + `ALL-LECTURE-SCRIPTS.md` 통합본
- 수강생 실습 워크북: `labs/` 7개
- 실습 점검 스크립트: `scripts/labs/check-p1.py`–`check-p4.py`
- 공통 프롬프트: `prompts/` 8개
- 문서 템플릿: `templates/` 10개
- 합성 fixture: `fixtures/project-1`–`project-4`
- 선택형 심화 자료: `supplements/production-hardening/` (이전 API/UI 분리 트랙 보존)
- HTML 사이트 빌드: `scripts/build-site.py` → `build/site/`

## 시작 파일

- `MASTER-GUIDE.md`
- `03-lecture-map.md`
- `ALL-LECTURE-SCRIPTS.md`
- `labs/README.md`
- `verification_report.txt`
- `scripts/validate-course-kit.py`
