# 29. 테스트 Agent와 Verification Loop 구축

- 구분: 프로젝트 2
- 권장 영상 길이: 18:00
- 시작 멘트: “프로젝트 2의 각 계층을 독립적으로 검증하고 Pull Request에서 자동으로 실패를 막는 CI를 만들겠습니다.”
- 종료 멘트: “로컬 검증과 GitHub Checks가 같은 완료 정의를 사용합니다.”

## 학습 목표

- 단위·API·UI·E2E 성격의 테스트 범위를 정한다.
- Verification Agent로 누락 케이스를 찾는다.
- GitHub Actions CI에서 동일 검증을 실행한다.

## 시작 상태

- 전체 기능 브랜치가 로컬에서 실행된다.
- GitHub 저장소에 Actions 실행 권한이 있다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:10 | 테스트 수보다 실패 비용에 따라 계층을 나눈다. 계산은 단위, 계약은 API, 상태는 UI, 사용자 흐름은 최소 E2E로 둔다. | 테스트 피라미드와 프로젝트 파일을 매핑한다. |
| 2:10–4:35 | Verification Agent에게 PRD 수용 기준과 현재 테스트를 읽혀 누락 매트릭스를 만들게 한다. | 수용 기준 대 테스트 표를 보여준다. |
| 4:35–7:10 | P0 누락인 동률, 0 분모, invalid URL, stale response, empty/error를 테스트로 보강한다. | 한 테스트를 실패시키고 구현 수정 없이 원인을 확인한다. |
| 7:10–9:45 | root verify 스크립트가 UI lint/test/build와 API tests를 순서대로 실행하게 한다. | Windows와 macOS 스크립트의 결과를 비교한다. |
| 9:45–12:30 | GitHub Actions에서 Node LTS와 Python 호환 버전을 설치하고 fixture만 사용한다. 실제 API 키는 CI에 필요하지 않다. | workflow diff와 첫 실행을 보여준다. |
| 12:30–15:10 | 캐시나 병렬화보다 재현성을 우선한다. 실패 로그가 어느 계층에서 났는지 명확히 이름 붙인다. | 의도적 lint 실패와 Checks 표시를 보여준다. |
| 15:10–18:00 | CI 통과 후 검증 보고서를 갱신하고 branch protection은 선택 보충으로 설명한다. | PR Checks와 local verification을 나란히 보여준다. |

## Codex 실습 프롬프트

```text
현재 프로젝트 2를 독립 Verification Agent로 검토하고 테스트 누락 매트릭스를 작성해라. 코드를 수정하지 마라.

필수 위험:
- competition ranking
- previous 0/missing
- CSV duplicate and invalid rows
- invalid URL query and back navigation
- stale API response
- loading, empty, error
- different currency comparison rejection
- secrets absent

그 결과에서 P0 테스트만 구현해라.
이후 root verify script와 GitHub Actions CI를 구성해라.
CI는 fixture만 사용하고 외부 API 키에 의존하지 않아야 한다.
로컬과 CI의 명령을 가능한 한 동일하게 유지해라.
```

## 수강생 실습 지시

1. 수용 기준-테스트 매트릭스를 만든다.
2. P0 누락 테스트를 추가한다.
3. root 검증 스크립트를 완성한다.
4. PR에서 CI 성공과 의도적 실패를 한 번씩 확인한다.

## Verification Gate

- [ ] CI가 외부 API와 비밀키 없이 동작한다.
- [ ] 로컬 검증과 CI가 같은 핵심 명령을 실행한다.
- [ ] 실패 단계 이름이 명확하다.
- [ ] P0 수용 기준마다 자동 또는 수동 검증 증거가 있다.
- [ ] 테스트 삭제나 완화로 CI를 통과시키지 않았다.

## 자주 발생하는 문제와 복구

- **CI에서만 경로·줄바꿈 실패**: 운영체제 종속 명령을 제거하고 저장소 루트 기준 경로를 사용한다.
- **Node/Python 버전 불일치**: 강의 호환 범위와 lockfile을 기준으로 workflow를 맞춘다.
- **E2E가 불안정**: 핵심 한 흐름만 유지하고 네트워크와 시간 의존성을 fixture로 고정한다.

## 체크포인트

- 권장 커밋: `ci: verify revenue dashboard on pull requests`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
