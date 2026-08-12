# Lab 3. 공시 캘린더 (15–18강)

정적 캘린더를 만들어 GitHub Pages로 배포하고, 공시 데이터를 갱신하는 첫 Codex Automation을 완성하는 프로젝트다.

- fixture: `fixtures/project-1/disclosures.json` — 가상 기업 3곳, 2026년 8월 공시 4건
- 점검 스크립트: `scripts/labs/check-p1.py`

## fixture 요약

| id | 회사 | 보고서 | status | eventDate | 비고 |
|---|---|---|---|---|---|
| D-001 | 한빛클라우드 | 반기보고서 | filed | 2026-08-03 | |
| D-002 | 새롬모빌리티 | 주요사항보고서 | filed | 2026-08-06 | |
| D-003 | 다온콘텐츠 | 분기보고서 제출 예상 | **expected** | 2026-08-14 | filedAt·sourceUrl 없음 |
| D-004 | 한빛클라우드 | [기재정정] 반기보고서 | filed | 2026-08-07 | D-001의 정정 공시 |

fixture에 함정 두 개가 포함되어 있다. **D-003은 예상 일정**이므로 확정 공시처럼 표시하면 안 되고, **D-004는 정정 공시**이므로 D-001과의 중복 처리 정책이 필요하다.

## 점검 스크립트 사용법

아래 명령은 데이터 파일이 강의 기준(고유 ID, 날짜 형식, filed/expected 규칙, timezone)을 충족하는지 검사한다. 실습 저장소에서는 자신의 `data/disclosures.json` 경로를 인자로 준다.

```bash
python3 scripts/labs/check-p1.py
```

기대 출력:

```text
공시 수: 4건 (filed 3 / expected 1)
검증 통과: 중복 없음, 날짜·상태·출처·timezone 규칙 충족
```

스크립트가 검사하는 4가지는 각각 다음 실패를 방지한다.

1. **중복 ID** — Automation이 같은 공시를 두 번 추가하는 멱등성 실패
2. **날짜 형식** — 캘린더 배치가 어긋나는 파싱 실패
3. **filed/expected 규칙** — 예상 일정이 확정 공시처럼 표시되는 오류
4. **timezone** — 수집시각이 하루 밀리는 오류

---

## 15강. 프로젝트 설명

1. 강의 프롬프트로 `docs/PRD.md`, `docs/automation.md`, `docs/verification/latest.md` 초안을 작성한다.
2. fixture 한 건을 골라 필드별로 "UI 표시용인지 검증용인지"를 적어 데이터 계약을 확정한다.

자가 점검:

- [ ] 산출물이 "캘린더 UI + JSON 데이터 + 자동 갱신 기록"으로 정의되어 있다.
- [ ] GitHub Pages가 정적 파일 제공만 한다는 점이 문서에 반영되어 있다 (서버 API 없음).
- [ ] 중복·날짜·출처 URL·수집시각 검증 기준이 있다.
- 커밋: `docs: define disclosure calendar course scope`

## 16강. 초안 구현과 GitHub Pages 배포

1. `index.html`, `app.js`, `styles.css`, `data/disclosures.json` 구조로 정적 사이트를 만든다.
2. 로컬 확인은 파일 직접 열기가 아니라 로컬 HTTP 서버로 한다. 브라우저의 `fetch`는 `file://`에서 동작하지 않기 때문이다.

```bash
# data/ 디렉터리의 JSON을 fetch로 읽으려면 HTTP 서버가 필요하다
python3 -m http.server 8080
# 브라우저에서 http://localhost:8080 접속
```

브라우저 확인 시나리오와 기대 화면:

| 시나리오 | 기대 화면 |
|---|---|
| 2026년 8월 표시 | 8/3, 8/6, 8/7에 filed 3건, 8/14에 expected 1건 |
| D-003 (8/14) | 색상 + **텍스트 배지**로 예상 일정임이 구분되고 원문 링크가 없음 |
| 2026년 9월 이동 | 빈 상태 안내 (흰 화면 아님) |
| data 파일 손상 후 새로고침 | invalid-data 안내 상태 |

3. push 후 저장소 Settings → Pages에서 배포를 활성화하고 공개 URL에서 같은 시나리오를 재검증한다.

자가 점검:

- [ ] 공개 URL에서 캘린더와 JSON이 로드된다. 404가 나면 절대 경로(`/data/...`)를 상대 경로로 수정한다.
- [ ] 시크릿 창에서도 최신 커밋 내용이 보인다 (배포 커밋 SHA 대조).
- [ ] API 키·토큰이 커밋에 없다.
- 커밋: `feat: publish disclosure calendar prototype`

## 17강. Loop 1 — Codex Scheduled와 Memory·Verification

1. 강의 프롬프트로 Automation(조사 → 정규화 → 검증 → 파일 갱신 → commit/push)을 설계한다.
2. 검증 단계에 위 점검 스크립트를 연결한다. Automation이 데이터를 갱신한 직후 이 명령이 실패하면 파일을 반영하지 않아야 한다.

```bash
# Automation의 검증 단계에서 실행할 명령
python3 scripts/labs/check-p1.py data/disclosures.json
```

3. 멱등성 리허설: 항목 하나를 수동으로 추가한 뒤 같은 입력으로 Automation을 다시 실행한다. 두 번째 실행에서 항목 수가 변하지 않아야 한다.
4. Memory 저장 구분을 확인한다 — 저장: 조사 규칙·필드 매핑·재발 방지 규칙 / 저장 금지: 당일 공시 내용·비밀값.

자가 점검:

- [ ] 검증 실패 시 data 파일과 원격 저장소가 변경되지 않는다 (임시 파일 작성 → 검증 → 교체 순서).
- [ ] 같은 입력 재실행에서 중복 항목이 생기지 않는다.
- [ ] ChatGPT Scheduled Tasks가 아니라 프로젝트 파일을 다루는 Codex Automation을 사용했다.
- 커밋: `feat: add disclosure update automation`

## 18강. Loop 1 동작 내역 확인

실행 기록을 다음 순서로 추적한다. 각 명령이 확인하는 내용을 함께 적는다.

```bash
git log --oneline -5        # Automation이 만든 커밋 존재 확인
git show --stat HEAD        # 변경 파일이 data/disclosures.json뿐인지 확인
git diff HEAD~1 -- data/disclosures.json   # 새 공시만 추가되었는지 확인
python3 scripts/labs/check-p1.py data/disclosures.json   # 갱신 후에도 규칙 충족 확인
```

마지막으로 Pages 공개 URL에서 새 일정이 보이는지, 배포 커밋 SHA가 위 커밋과 일치하는지 확인한다.

자가 점검:

- [ ] 새 항목 수와 JSON diff가 일치한다.
- [ ] 커밋 SHA와 Pages 배포가 연결된다.
- [ ] 새 공시가 없는 실행이 "변경 없음"으로 정상 종료된다 (실패가 아니다).
- 커밋: `docs: record disclosure automation run`

## 복구

- **공개 URL에서 JSON 404**: base 경로 문제다. `/data/...`를 `./data/...`로 수정한다.
- **같은 공시가 두 번 추가됨**: 고유 ID 생성 규칙과 기존 데이터 비교 단계를 수정한다.
- **Automation이 승인 대화창에서 정지**: 대화형 단계를 제거하고 허용 명령을 최소 범위로 사전 지정한다.
