# Loop Engineering Labs Starter

루프 엔지니어링 강의 실습 저장소의 시작점이다. 코드보다 규칙과 fixture를 먼저 제공한다. Codex에 `AGENTS.md`, `docs/PRD.md`, 해당 강의의 프롬프트를 읽게 한 뒤 계획부터 생성한다.

## 디렉터리 구조

```text
├─ AGENTS.md          # Agent 작업 규칙 (수정 범위·검증·안전 정책)
├─ data/              # Automation이 갱신하는 데이터 파일
├─ staging/           # Sub Agent 제안 파일 (검수 전 병합 금지)
├─ fixtures/          # 프로젝트별 합성 데이터 (키트에서 복사됨)
├─ docs/              # PRD, 결정 기록, 데이터 출처, Memory, Verification
├─ scripts/           # 환경 점검·검증·프로젝트별 점검 스크립트
├─ logs/automation/   # Automation 실행 기록
└─ reports/           # 일일 리포트 산출물 (프로젝트 3 이후)
```

## 권장 실행 순서

1. `./scripts/check-env.sh`(또는 `.ps1`)로 Git, GitHub CLI, Node.js, Python 환경을 확인한다.
2. 프로젝트 PRD와 `docs/data-sources.md`를 작성한다.
3. fixture를 읽는 정적 화면을 먼저 완성한다.
4. 프로젝트 전용 Sub Agent와 Automation Loop를 구성한다.
5. `./scripts/verify.sh`를 통과시키고 Verification 문서를 갱신한다.
6. 실제 데이터 소스는 이용 조건 확인 후 마지막에 연결한다.
7. 작은 커밋과 PR로 변경을 검토한다.

## 로컬 확인

정적 화면은 파일 직접 열기가 아니라 로컬 HTTP 서버로 확인한다.

```bash
python3 -m http.server 8080
```

## 프로젝트별 점검

`labs/` 워크북의 기대 결과와 대조한다.

```bash
python3 scripts/labs/check-p1.py data/disclosures.json     # 프로젝트 1
python3 scripts/labs/check-p2.py data/companies.json data/revenues.json  # 프로젝트 2
python3 scripts/labs/check-p3.py data/market/<거래일>.csv   # 프로젝트 3
python3 scripts/labs/check-p4.py data/observations.json    # 프로젝트 4
```
