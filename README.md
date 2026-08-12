# 루프 엔지니어링 실습형 강의 제작 키트

47개 항목(시간 표기 46강, 상세 합계 10:37:49)의 실습 강의를 촬영·운영하기 위한 제작 자료다. 과정의 중심은 한 번의 AI 코드 생성이 아니라 다음 네 요소를 반복 가능한 개발 루프로 구성하는 것이다.

1. **Automation**: 조사·검증·반영을 일정에 따라 반복하고 실패 상태를 기록한다.
2. **Sub Agent**: 조사·검수·수집을 독립 작업으로 분리하고 결과만 통합한다.
3. **Memory**: 재사용 가능한 규칙과 재발 방지 결정을 다음 루프의 입력으로 보존한다.
4. **Verification**: 검증 스크립트와 실행 증거로 완료를 증명한다.

## 본편 프로젝트 구성

| 프로젝트 | 강의 | 산출물 | 배포 |
|---|---|---|---|
| 공시 캘린더 | 15–18 | 정적 캘린더 + 공시 갱신 Automation | GitHub Pages |
| 스타트업랭크 | 19–30 | 매출 순위 대시보드 + 조사 Agent 3종 + Loop 2종 | Cloudflare Pages |
| 특징주 분석기 | 31–38 | 상위 30개 일일 리포트 + 뉴스 Agent + 테마 Top 3 | 정적 리포트 |
| 최저가 검색기 | 39–46 | 판매처 Agent 4종 + 일일 가격 Loop | 연재 진행중 |

본편 최소 구현은 정적 HTML/CSS/JavaScript와 저장소 데이터 파일이다. API 서버·DB 기반 심화 구성은 `supplements/production-hardening/`에 분리되어 있다.

## 디렉터리 구조

```text
loop-engineering-course-kit/
├─ README.md               # 키트 소개 (이 문서)
├─ MASTER-GUIDE.md         # 제작·실행·검증 기준의 시작점
├─ 03-lecture-map.md       # 원본 정합성 기준 47개 항목의 제목·시간·문서 경로
├─ ALL-LECTURE-SCRIPTS.md  # 47개 항목 통합 대본
├─ lectures/               # 강의별 대본 47개
├─ labs/                   # 수강생용 실습 워크북 (점검 스크립트·기대 결과 포함)
├─ prompts/                # 복사해서 Codex에 입력하는 공통 프롬프트
├─ templates/              # AGENTS.md, PRD, 검증 보고서, PR 본문 등
├─ fixtures/               # 프로젝트별 합성 데이터 (project-1 ~ project-4)
├─ scripts/                # 환경 점검·부트스트랩·검증·사이트 빌드
│  └─ labs/                # 프로젝트별 실습 점검 스크립트 (check-p1 ~ check-p4)
├─ starter-repo/           # 실습 저장소 시작점
├─ docs/                   # 운영 문서 (교육 설계·강사/수강생 지침·평가 루브릭·보정 이력)
├─ supplements/            # 수료 체크리스트와 선택형 심화 자료 (이전 API/UI 트랙 보존)
└─ build/site/             # HTML 빌드 결과 (생성물, 커밋 대상 아님)
```

## 강의 운영의 핵심 규칙

- 모든 프로젝트는 **fixture에서 먼저 성공**시킨 뒤 허용된 실제 데이터 소스로 전환한다.
- Automation은 조사 → 정규화 → 검증 → 반영 순서를 지키고, 검증 실패 시 파일과 원격 저장소를 변경하지 않는다.
- 같은 입력의 재실행이 중복 데이터를 생성하지 않아야 한다(멱등성).
- 비밀값은 `.env`와 런타임 설정에만 두고 프롬프트·로그·영상·Git에 남기지 않는다.
- 금융 관련 프로젝트는 근거 기반 요약만 하며 투자 추천·목표가·확정 인과를 생성하지 않는다.
- 가격 수집은 로그인·CAPTCHA·접근제한·호출한도 우회를 구현하지 않는다.
- 47번 항목은 이벤트 공지이며 마감 시 삭제한다. 수료 체크리스트는 `supplements/course-completion-checklist.md`에 유지한다.

## 사용 방법

1. `scripts/check-env.sh`(또는 `.ps1`)로 환경을 확인한다.
2. `scripts/bootstrap-lab.sh`(또는 `.ps1`)로 실습 저장소를 생성한다.
3. `labs/README.md`에서 해당 강의의 워크북을 연다.
4. 각 강의 파일의 Codex 프롬프트를 실행하고 워크북의 기대 결과와 대조한다.
5. 자가 점검표 통과 후 체크포인트 커밋을 만든다.

## 키트 자체 검증

```bash
python3 scripts/validate-course-kit.py
```

검증기는 47개 강의 파일, 필수 섹션, 강의 맵과의 시간 일치(합계 10:37:49, 47강 미표기), fixture 형식, 상대 링크를 확인한다.

## HTML 빌드와 로컬 서버

```bash
python3 scripts/build-site.py            # build/site/에 정적 HTML 생성
python3 scripts/build-site.py --serve    # 빌드 후 http://localhost:8899 에서 열람
```

생성되는 사이트는 상단 메뉴, 좌측 목차(문서·워크북·섹션별 강의), 페이지 하단 이전·다음 문서 내비게이션을 포함한다.
