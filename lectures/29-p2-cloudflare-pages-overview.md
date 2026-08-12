# 29. Cloudflare Pages 개요 & Cloudflare Pages 회원가입하기

- 구분: 프로젝트 2 · 웹서비스 매출 대시보드
- 원본 재생시간: 08:47
- 원 과정 게시일/마지막 업데이트일: 2026-08-10
- 시작 멘트: “Cloudflare Pages가 Git 저장소 변경을 어떻게 정적 사이트로 배포하는지 보고 계정과 권한을 준비하겠습니다.”
- 종료 멘트: “Git 연동, 프로덕션 브랜치, 빌드 명령, 출력 디렉터리의 의미를 이해하고 배포 준비를 마쳤습니다.”

## 학습 목표

- Cloudflare Pages의 Git 연동 배포 흐름을 이해한다.
- 계정 생성과 GitHub App 저장소 접근 범위를 최소화한다.
- 프로젝트의 빌드 명령·출력 디렉터리·프로덕션 브랜치를 정한다.

## 시작 상태

- 프로젝트 2 저장소와 정적 빌드 결과를 준비한다.
- 개인정보가 없는 촬영용 Cloudflare 계정을 사용한다.
- GitHub App 접근을 특정 저장소로 제한할 준비를 한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–1:14 | Pages는 Git push마다 빌드·배포하고 PR Preview를 제공할 수 있다. | Cloudflare Pages 개념 화면을 보여준다. |
| 1:14–3:00 | 계정을 만들고 Workers & Pages 메뉴를 찾는다. | 가입·로그인 절차를 시연한다. |
| 3:00–5:12 | GitHub 연결 시 모든 저장소가 아니라 선택한 저장소만 허용한다. | GitHub App 권한 화면을 설명한다. |
| 5:12–7:23 | 정적 HTML과 Vite의 빌드 설정 차이를 정리한다. | 빌드 명령과 output directory 표를 작성한다. |
| 7:23–8:47 | 다음 강의에서 사용할 프로젝트 설정값을 체크리스트에 기록한다. | production branch, root, build, output을 확정한다. |

## 핵심 설계 메모

- Git 연동 프로젝트는 push에 따라 자동 배포될 수 있으므로 브랜치 정책을 확인한다.
- 정적 HTML은 빌드 단계가 없을 수 있고 Vite는 일반적으로 `npm run build`와 `dist`를 사용한다.
- Cloudflare에 GitHub 전체 계정 접근을 불필요하게 허용하지 않는다.

## Codex 실습 프롬프트

```text
현재 프로젝트를 읽고 Cloudflare Pages 배포 설정표를 작성해라. 파일은 수정하지 마라.
- framework 또는 static HTML 여부
- production branch
- root directory
- build command
- build output directory
- 필요한 환경 변수와 공개 가능 여부
- SPA 직접 경로 접근 시 필요한 처리
- GitHub App에 필요한 최소 저장소 접근

근거가 없는 설정값은 추정하지 말고 확인할 파일과 명령을 적어라.
```

## 수강생 실습 지시

1. Cloudflare 계정을 만든다.
2. Workers & Pages 메뉴를 찾는다.
3. GitHub App 접근을 실습 저장소로 제한한다.
4. 배포 설정표를 완성한다.

## Verification Gate

- [ ] 실습 저장소만 GitHub App 접근 대상으로 선택했다.
- [ ] 프로덕션 브랜치가 명확하다.
- [ ] 빌드 명령과 출력 디렉터리가 실제 프로젝트와 일치한다.
- [ ] 비밀 환경변수가 정적 번들에 노출되지 않는다.

## 동작 확인 증거

- 필수 증거: 계정 준비 체크, GitHub App 권한, 배포 설정표
- 강의 종료 시 성공 여부뿐 아니라 실행 명령, 변경 diff, 실패·경고를 함께 남긴다.

## 자주 발생하는 문제와 복구

- **저장소가 목록에 없음**: GitHub App 설치 대상과 조직 권한을 확인한다.
- **output directory 혼동**: 로컬 빌드 후 생성된 디렉터리를 확인한다.
- **모든 저장소 권한 승인**: Only select repositories로 범위를 줄인다.

## 체크포인트

- 권장 커밋: `docs: add Cloudflare Pages deployment plan`
- 다음 강의 시작 전에 `git status`와 관련 검증을 다시 실행한다.

## 강사 메모

- 회원가입 UI는 바뀔 수 있으므로 메뉴 이름보다 개념과 검증값을 중심으로 촬영한다.
