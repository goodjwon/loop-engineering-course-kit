# 수강생 실습 워크북

`lectures/`가 강사용 진행 대본이라면, 이 디렉터리는 수강생이 실습 중 옆에 두고 따라 하는 워크북이다. 각 워크북은 다음으로 구성된다.

- 강의별 실습 절차와 실행 명령
- `fixtures/`에서 미리 계산한 **기대 결과** — 실습 결과를 수치로 대조
- Verification Gate를 실행 가능한 명령·시나리오로 구체화한 자가 점검표
- 실패 시 복구 절차와 체크포인트 커밋

## 워크북 목록

| 워크북 | 대상 | 내용 |
|---|---|---|
| [Lab 1](lab-01-loop-basics.md) | 1–2강 | 루프 엔지니어링 개념 워크시트 |
| [Lab 2](lab-02-environment.md) | 3–14강 | 개발 환경 설치 점검 기록표 |
| [Lab 3](lab-03-disclosure-calendar.md) | 15–18강 | 공시 캘린더 — GitHub Pages 배포와 첫 Automation |
| [Lab 4](lab-04-startup-rank.md) | 19–30강 | 스타트업랭크 — 조사 Agent 3종, Loop 2개, Cloudflare Pages |
| [Lab 5](lab-05-featured-stocks.md) | 31–38강 | 특징주 분석기 — 상위 30개, 뉴스 Agent, 테마 Top 3, 7일 확장 |
| [Lab 6](lab-06-price-tracker.md) | 39–46강 | 최저가 검색기 — 판매처 Agent 4종과 일일 가격 Loop |

47번 항목은 실습이 아니라 마감 시 삭제되는 이벤트 공지이므로 워크북이 없다.

## 사용 방법

1. `scripts/bootstrap-lab.sh`(또는 `.ps1`)로 생성한 실습 저장소에서 진행한다.
2. 강의 영상을 보며 워크북의 같은 번호 섹션을 따라 한다.
3. 각 섹션의 **기대 결과**와 실제 결과를 대조한다. 다르면 "복구" 항목을 먼저 확인한다.
4. 자가 점검표를 모두 통과한 뒤 체크포인트 커밋을 만든다.

기대 결과의 수치는 모두 `fixtures/project-N/`의 합성 데이터에서 계산한 값이다. 정상 fixture를 수정하면 워크북 기대값과 어긋난다.
