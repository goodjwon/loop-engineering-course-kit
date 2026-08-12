# Lab 4. 스타트업랭크 — 웹서비스 매출 대시보드 (19–30강)

조사 Agent 3종(기업 발견·매출 조사·자료 검수)과 Loop 2개(매일 50개 추가·링크/폐업 검수)를 만들고 Cloudflare Pages로 배포하는 프로젝트다.

- fixture: `fixtures/project-2/companies.json`, `fixtures/project-2/revenues.json`
- 점검 스크립트: `scripts/labs/check-p2.py`

## fixture 요약과 기대 순위

합성 기업 5곳, 매출 레코드 5건. 함정 두 개가 포함되어 있다 — C-002의 **거래액(gross_transaction_value) 2,100억**은 매출이 아니므로 순위에서 제외해야 하고, C-004는 **not_found**(공개 수치 없음)이므로 순위에 넣지 않아야 한다.

점검 스크립트는 데이터 계약 검증(ID 중복·참조 무결성·음수 금액)과 순위 계산을 함께 수행한다.

```bash
python3 scripts/labs/check-p2.py
```

기대 출력:

```text
기준: period=2025, metric=revenue, currency=KRW
순위 대상 3건 / 제외 2건 (거래액·not_found 등)
  1위 누리커머스(누리샵) 45,600,000,000원 [official]
  2위 가온소프트(가온메모) 18,200,000,000원 [official]
  2위 해솔플레이(해솔TV) 18,200,000,000원 [estimate]
검증 통과: ID·참조·금액 규칙 충족
```

읽는 방법:

- 거래액을 매출로 취급하면 C-002가 2,100억으로 계산되어 순위 전체가 왜곡된다. **제외 2건**이 그 함정을 확인하는 수치다.
- 182억 동률 2곳은 **공동 2위**다. 하나가 3위로 밀리면 순위 계산이 잘못된 것이다.
- `[official]`/`[estimate]` 라벨은 출처 유형 표시 의무를 확인한다.

---

## 19강. 프로젝트 설명과 Preview

세 Agent와 두 Loop의 책임을 표로 작성하고 PRD에 수용 기준을 기록한다.

| 구성 요소 | 입력 | 출력 | 금지 |
|---|---|---|---|
| company-discovery | 기존 companies.json | 비상장 기업 후보 + 근거 URL | 매출 조사, 원본 수정 |
| revenue-research | 승인된 후보 | 매출 레코드 제안 + 원문 값 | 환율 환산, 추정 생성 |
| data-validator | 두 Agent의 staging | approved/rejected/needs_review 판정 | 조사 결과 무검토 승인 |
| Loop 1 | 세 Agent 오케스트레이션 | 매일 최대 50개 신규 기업 | 검수 전 병합 |
| Loop 2 | 기존 기업 목록 | 링크·폐업 상태 재검수 제안 | 단일 실패로 폐업 확정 |

- [ ] 매출액·거래액·투자유치액이 구분되어 있다.
- 커밋: `docs: define startup rank workflow`

## 20강. 초안 구현

1. `data/companies.json`과 `data/revenues.json` 스키마를 fixture와 같은 필드로 만든다.
2. 정적 순위표·검색·출처 패널을 구현하고 로컬 서버(`python3 -m http.server 8080`)로 확인한다.
3. 점검 스크립트를 자신의 데이터로 실행한다.

```bash
python3 scripts/labs/check-p2.py data/companies.json data/revenues.json
```

- [ ] 화면 순위가 위 기대 출력과 일치한다 (1위 456억, 공동 2위 182억 두 곳).
- [ ] 거래액 레코드가 순위 화면에 섞이지 않고 별도 표시된다.
- [ ] 출처 유형·기준연도·원문 링크가 순위 행마다 보인다.
- 커밋: `feat: add startup rank prototype`

## 21강. Sub Agent 1 — 기업 목록 조사

1. 포함·제외 기준(웹서비스 기반, 비상장)을 문서화하고 Agent 출력 스키마를 고정한다.
2. 후보 5개 리허설을 실행한다. Agent는 후보 파일만 작성하고 `companies.json`을 수정하지 않는다.
3. 리허설 후 확인: `git status`에서 변경 파일이 staging 후보 파일뿐인지 본다.

- [ ] 비상장 근거가 없는 후보는 `unknown`으로 표시된다.
- [ ] 기존 회사의 별칭·서비스명까지 비교해 중복이 차단된다.
- 커밋: `feat: add company discovery subagent`

## 22강. Sub Agent 2 — 매출 조사

기업 3개 리허설에서 다음을 확인한다.

- [ ] 원문 값(예: "456억 원")과 정규화 값(45600000000)이 함께 보존된다.
- [ ] 매출과 거래액이 metric 필드로 구분된다 — fixture의 C-002 사례가 기준이다.
- [ ] 공개 수치를 찾지 못한 기업이 `not_found`로 기록된다 (임의 추정 금지).
- 커밋: `feat: add revenue research subagent`

## 23강. Sub Agent 3 — 자료 검수

1. 검수 규칙과 reason code를 정의하고, 오류 사례(중복·단위 오류·근거 불충분)를 staging에 만들어 판정을 확인한다.
2. approved만 dry-run 병합한 뒤 전체 검증을 실행한다.

```bash
# 병합 결과가 계약을 지키는지 확인하는 명령 — 병합 스크립트의 마지막 단계로 사용한다
python3 scripts/labs/check-p2.py data/companies.json data/revenues.json
```

- [ ] 억원/백만원 단위 오류가 rejected로 판정된다.
- [ ] needs_review가 자동 병합되지 않는다.
- 커밋: `feat: add independent data validation subagent`

## 24강. Loop 1 — 매일 50개 추가

1. 상한 5개로 dry-run을 실행한다.
2. **같은 run_date로 두 번째 실행**을 한다 — 기대 결과는 "변경 없음"이다.
3. 상한을 50으로 올리고 일정을 저장한다. 50은 목표가 아니라 상한이므로, 근거 부족 시 더 적게 추가하고 정상 종료해야 한다.

- [ ] 한 실행의 신규 기업이 상한을 넘지 않는다.
- [ ] 실행 보고서에 추가·반려·보류·오류 수가 있다.
- [ ] 검증 실패율 20% 초과 시 병합·push가 중단된다.
- 커밋: `feat: automate daily company discovery loop`

## 25강. Loop 1 확인과 gh 권한

읽기 전용 진단 명령을 순서대로 실행하고 각 결과를 기록한다.

```bash
git status --short   # 로컬 변경 유무 — Automation이 남긴 미커밋 파일 확인
git remote -v        # push 대상 저장소 확인
gh auth status       # 인증 계정 확인 — 다른 계정이면 push가 다른 저장소로 갈 수 있다
gh repo view         # 저장소 접근 가능 여부 확인
gh pr status         # 현재 브랜치의 PR 연결 상태 확인
```

오류를 네 유형으로 분류한다: ① gh 미인증 ② 네트워크 미승인 ③ 저장소 쓰기 권한 없음 ④ 보호 브랜치 거부. 각각 해결 방법이 다르므로 오류 메시지를 먼저 읽는다.

- [ ] Automation에 필요한 쓰기 범위가 전용 브랜치로 제한되어 있다.
- [ ] 토큰·인증 코드가 문서와 화면에 없다.
- 커밋: `docs: record gh sandbox permission policy`

## 26강. 원격 변경의 로컬 반영

```bash
git status --short --branch   # 동기화 전 로컬 상태 확인 (변경이 있으면 commit 또는 stash)
git fetch origin              # 원격 참조만 갱신 — 작업 파일은 바뀌지 않는다
git log --oneline --graph --all -n 15   # 로컬과 origin의 커밋 차이를 그래프로 확인
git pull --ff-only            # fast-forward 가능한 경우에만 반영 — 충돌 위험 차단
```

- [ ] 로컬 미커밋 변경을 잃지 않았다.
- [ ] pull 후 `python3 scripts/labs/check-p2.py data/companies.json data/revenues.json`이 통과한다.
- 커밋: `chore: sync automation results from remote`

## 27강. Loop 2 — 링크·폐업 검수

1. link_status(http 응답 기준)와 service_status(운영 상태)를 별도 필드로 설계한다.
2. 오탐 fixture 4종(403, 429, timeout, 리디렉션)으로 dry-run한다 — **모두 폐업 판정이 나오면 안 된다.**

- [ ] 폐업 판정에 공식 종료 공지 등 복수 근거와 confidence가 있다.
- [ ] 상태 변경이 staging에 제안되고 검수 후에만 반영된다.
- [ ] 실제 호출에 속도 제한과 재시도 상한이 있다.
- 커밋: `feat: add link and closure review loop`

## 28강. Loop 2 확인과 정책 완화

1. 오탐을 유형별로 분류하고 정책 전후 판정표를 만든다. "완화"는 기준 삭제가 아니라 일시 오류를 `temporary_unreachable` 보류 상태로 분류하는 것이다.
2. 정책 변경 후 회귀 검증: 기존 정상 링크와 실제 종료 fixture의 판정이 유지되어야 한다.
3. 원격 반영은 main 직접 push가 아니라 전용 브랜치 + PR로 수행한다.

- [ ] 대량 상태 변경(임계값 초과)이 수동 승인으로 차단된다.
- [ ] 정책 변경 이유가 버전관리 문서에 남는다.
- 커밋: `fix: reduce false closure detections`

## 29강. Cloudflare Pages 준비

배포 설정표를 완성한다. 다음 강의에서 그대로 입력한다.

| 항목 | 정적 HTML인 경우 | Vite 등 빌드 도구인 경우 |
|---|---|---|
| production branch | main | main |
| build command | (없음) | `npm run build` |
| output directory | `/` 또는 사이트 루트 | `dist` |

- [ ] GitHub App 접근을 실습 저장소 하나로 제한했다 (Only select repositories).
- 커밋: `docs: add Cloudflare Pages deployment plan`

## 30강. Cloudflare Pages 배포

1. 저장소를 연결하고 설정표 값으로 첫 배포를 실행한다.
2. `pages.dev` URL에서 확인: 첫 화면, 데이터 JSON 200 응답, 검색·정렬, 출처 링크, 새로고침.
3. 데이터 파일에 작은 변경을 커밋해 **자동 재배포**를 확인한다 — 커밋 SHA, 배포 로그, 공개 화면이 같은 변경을 가리켜야 한다.

- [ ] 빌드 로그가 성공이고 production URL이 열린다.
- [ ] Loop가 push한 커밋도 같은 배포 경로를 따른다.
- 커밋: `chore: deploy startup rank to Cloudflare Pages`

## 복구

- **순위에 2,100억이 나타남**: metric 필터가 빠졌다. `revenue`만 순위 대상으로 제한한다.
- **공동 2위가 3위로 밀림**: 동률 처리(competition ranking)가 빠졌다. check-p2.py의 순위 계산부를 참고한다.
- **빌드 성공인데 빈 화면**: base 경로와 데이터 fetch 경로를 확인한다.
- **50개를 채우려고 근거 약한 기업이 추가됨**: 50은 상한이다. 품질 기준을 우선하고 미달 시 정상 종료한다.
