# 수료 체크리스트

이벤트 공지(47번 항목)와 무관하게 유지되는 과정 수료 점검표다. 네 프로젝트의 저장소에서 아래 증거를 확인한다.

## 프로젝트별 완료 증거

| 프로젝트 | 완료 증거 | 확인 명령 |
|---|---|---|
| 공시 캘린더 | Pages 공개 URL + Automation 실행 기록 + 데이터 검증 통과 | `python3 scripts/labs/check-p1.py data/disclosures.json` |
| 스타트업랭크 | Cloudflare Pages URL + Agent 3종 + Loop 2종 실행 보고서 | `python3 scripts/labs/check-p2.py data/companies.json data/revenues.json` |
| 특징주 분석기 | published 일일 리포트 + 7일 확장 회귀 통과 | `python3 scripts/labs/check-p3.py data/market/<거래일>.csv` |
| 최저가 검색기 | 네 판매처 contract test + 오류 수정 커밋 + 연재 상태 기록 | `python3 scripts/labs/check-p4.py data/observations.json` |

## 공통 점검

- [ ] 각 저장소에 PRD, 데이터 계약, 검증 명령, 실행 보고서가 있다.
- [ ] Automation 실행이 조사·검증·반영 단계로 추적된다.
- [ ] Memory에 재사용 규칙만 있고 당일 데이터·비밀값이 없다.
- [ ] 커밋 이력에 API 키·토큰·개인정보가 없다.
- [ ] 합성 fixture와 실제 데이터의 경계가 문서에 명시되어 있다.
- [ ] 금융 관련 산출물에 투자 조언이 아니라는 고지가 있다.

## 다음 프로젝트에 재사용할 패턴

1. fixture 우선 — 화면과 검증을 fixture로 완성한 뒤 실제 소스를 연결한다.
2. staging 분리 — Agent는 제안 파일만 작성하고 검수 통과분만 원본에 병합한다.
3. 멱등성 키 — 같은 입력 재실행이 중복을 생성하지 않게 한다.
4. 읽기 전용 진단 우선 — `git status`, `gh auth status`로 상태를 확인한 뒤 쓰기 작업을 승인한다.
5. repair loop — 실패 재현 fixture 없이 수정하지 않는다.
