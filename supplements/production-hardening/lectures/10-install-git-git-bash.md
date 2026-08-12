# 10. Git, Git Bash 설치

- 구분: 섹션 3
- 권장 영상 길이: 06:23
- 시작 멘트: “Windows에는 Git과 Git Bash를 설치하고, macOS에서는 기존 Git 상태를 확인한 뒤 공통 설정을 맞추겠습니다.”
- 종료 멘트: “두 운영체제에서 같은 저장소를 다룰 수 있는 Git 기본 구성이 끝났습니다.”

## 학습 목표

- Git 설치 여부와 실행 경로를 확인한다.
- 사용자 이름, 이메일, 기본 브랜치를 설정한다.
- Git Bash와 PowerShell의 경로 표현 차이를 이해한다.

## 시작 상태

- 커밋에 사용할 공개 가능한 이름과 GitHub 이메일을 정한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–1:25 | Windows는 공식 Git 설치 프로그램을 사용하고 Git Bash를 함께 설치한다. 기본 옵션은 유지하되 기본 브랜치는 main으로 맞춘다. | 설치 화면에서 PATH와 기본 브랜치 옵션을 짚는다. |
| 1:25–2:30 | macOS는 `git --version`을 먼저 확인한다. 명령이 없으면 운영체제가 안내하는 Command Line Tools 또는 공식 설치 경로를 사용한다. | macOS 확인 명령을 보여준다. |
| 2:30–4:10 | 커밋 작성자 이름과 이메일을 설정한다. 비공개 이메일을 원하면 GitHub의 noreply 주소를 사용한다. | `git config --global user.name`, `user.email`, `init.defaultBranch main`을 실행한다. |
| 4:10–5:20 | 줄바꿈 설정은 운영체제 차이로 불필요한 전체 diff를 만들 수 있다. 저장소의 `.gitattributes`를 우선하고 전역 설정은 신중히 한다. | 간단한 `.gitattributes` 예시를 보여준다. |
| 5:20–6:23 | 빈 폴더에서 저장소를 초기화하고 첫 상태를 확인한다. | `git init`, `git status`, `git config --list --show-origin` 일부를 확인한다. |

## Codex 실습 프롬프트

이 강의는 설치·운영 안내 중심이므로 별도 구현 프롬프트가 없습니다.

## 수강생 실습 지시

1. Git 설치 후 새 터미널을 연다.
2. 이름, 이메일, 기본 브랜치를 설정한다.
3. 빈 폴더에서 `git init`과 `git status`를 실행한다.

## Verification Gate

- [ ] `git --version`이 정상 출력된다.
- [ ] `git config --global user.name`과 `user.email`이 의도한 값이다.
- [ ] 새 저장소의 기본 브랜치가 main이다.

## 자주 발생하는 문제와 복구

- **Git Bash만 되고 PowerShell은 안 됨**: PATH 옵션과 새 터미널 여부를 확인한다.
- **회사 PC에서 설치 차단**: 승인된 사내 배포 경로를 사용하고 임의 포터블 버전을 내려받지 않는다.
- **줄바꿈 전체 diff**: 파일을 저장하기 전에 `.gitattributes`와 편집기 줄바꿈을 확인한다.

## 체크포인트

- 권장 커밋: `chore: configure Git identity`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
