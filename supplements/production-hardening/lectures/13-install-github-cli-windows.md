# 13. GitHub CLI 설치 (Windows 환경)

- 구분: 섹션 3
- 권장 영상 길이: 02:41
- 시작 멘트: “Windows에 GitHub CLI를 설치하고 브라우저 인증으로 실습 저장소 접근을 확인하겠습니다.”
- 종료 멘트: “Windows 터미널에서 GitHub 인증과 저장소 조회가 정상 동작합니다.”

## 학습 목표

- Windows에 gh를 설치한다.
- 브라우저 기반으로 GitHub 계정을 인증한다.
- 인증 상태와 현재 저장소를 확인한다.

## 시작 상태

- GitHub 로그인과 Git 설치가 완료되어 있어야 한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–0:45 | 공식 설치 경로 또는 Windows Package Manager를 사용한다. 설치 명령을 실행하기 전 패키지 이름이 GitHub CLI인지 확인한다. | `winget install --id GitHub.cli` 예시와 공식 페이지를 보여준다. |
| 0:45–1:20 | 새 PowerShell에서 버전을 확인한다. | `gh --version`, `where gh`를 실행한다. |
| 1:20–2:10 | `gh auth login`에서 GitHub.com, HTTPS, 브라우저 인증을 선택한다. 인증 코드는 영상에서 가린다. | 인증 절차를 시연한다. |
| 2:10–2:41 | 실습 저장소에서 인증 상태와 저장소 정보를 읽는다. | `gh auth status`, `gh repo view`를 실행한다. |

## Codex 실습 프롬프트

이 강의는 설치·운영 안내 중심이므로 별도 구현 프롬프트가 없습니다.

## 수강생 실습 지시

1. gh 설치 후 새 PowerShell을 연다.
2. 브라우저 인증을 완료한다.
3. 실습 저장소에서 `gh repo view`를 실행한다.

## Verification Gate

- [ ] `gh --version`이 정상 출력된다.
- [ ] `gh auth status`가 의도한 계정을 표시한다.
- [ ] `gh repo view`가 현재 저장소를 찾는다.

## 자주 발생하는 문제와 복구

- **winget 없음**: 공식 설치 프로그램을 사용한다.
- **다른 GitHub 계정으로 인증됨**: `gh auth logout` 후 올바른 계정으로 다시 로그인한다.
- **저장소를 찾지 못함**: Git 저장소 폴더인지와 remote 설정을 확인한다.

## 체크포인트

- 권장 커밋: `chore: verify Windows GitHub CLI`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
