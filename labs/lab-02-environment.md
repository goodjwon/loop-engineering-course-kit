# Lab 2. 개발 환경 설치 점검 기록표 (3–14강)

설치 강의(3–14강)를 진행하며 이 표를 채운다. 완성한 표는 실습 저장소의 `docs/verification/environment.md`로 저장해 첫 커밋으로 남긴다.

## 1. 환경 정보

| 항목 | 값 |
|---|---|
| 운영체제 / 버전 | |
| 칩 (Mac: `uname -m`) | |
| 기본 셸 (Windows: PowerShell 또는 Git Bash 중 택1) | |

한 강의 안에서 셸을 혼용하지 않는다. 여기서 정한 셸을 과정 끝까지 사용한다.

## 2. 도구별 확인 명령과 기록

각 강의를 마칠 때마다 해당 행을 채운다. 버전 숫자보다 **명령이 오류 없이 실행되는지**가 기준이다.

| 강의 | 도구 | 확인 명령 | 결과 | 통과 |
|---|---|---|---|---|
| 4·5강 | Codex App | 실습 폴더 열기 + 아래 3절 테스트 프롬프트 | | [ ] |
| 6·7강 | Node.js LTS | `node -v` / `npm -v` / `which node`(`where node`) | | [ ] |
| 8강 | Python | `python3 --version`(macOS) 또는 `py -V`(Windows) | | [ ] |
| 8강 | 가상환경 | `.venv` 활성화 후 `python -c "import sys; print(sys.executable)"` → 경로가 `.venv` 내부 | | [ ] |
| 10강 | Git | `git --version` / `git config --global user.name` / `user.email` | | [ ] |
| 10강 | 기본 브랜치 | `git config --global init.defaultBranch` → `main` | | [ ] |
| 11강 | GitHub 계정 | 로그인 + 2단계 인증 + 비공개 실습 저장소 1개 | | [ ] |
| 13·14강 | GitHub CLI | `gh --version` / `gh auth status` / `gh repo view` | | [ ] |

## 3. Codex 첫 안전 점검 (4·5강)

실습 폴더를 Local 모드로 연 뒤 아래 프롬프트를 실행한다. **파일이 하나도 수정되지 않아야 정상이다.**

```text
현재 프로젝트를 수정하지 마라.
1. Git 저장소인지 확인해라.
2. 읽은 AGENTS.md 또는 프로젝트 지침 파일을 알려라.
3. 현재 작업 디렉터리와 변경된 파일이 있는지 요약해라.
```

기대 결과: 응답 후 `git status`가 `nothing to commit, working tree clean`을 출력한다.

## 4. 일괄 점검

모든 설치가 끝나면 환경 점검 스크립트를 실행한다.

```bash
./scripts/check-env.sh        # macOS/Linux/Git Bash
```
```powershell
./scripts/check-env.ps1       # Windows PowerShell
```

기대 결과: Git, GitHub CLI, Node.js, Python이 모두 확인된다. 누락 도구가 있으면 해당 강의로 돌아간다.

## 복구

- **설치 직후 명령을 찾지 못함**: 터미널을 전부 닫고 새로 열어 PATH를 다시 읽는다.
- **터미널과 Codex 통합 터미널의 버전 불일치**: 설치 방식이 혼재된 상태다. `which -a node`(또는 `where node`)로 중복을 확인하고 하나만 남긴다.
- **PowerShell에서 `.venv` 활성화 실패**: 실행 정책을 전역으로 완화하지 말고 현재 프로세스 범위로만 허용하거나 `cmd` 활성화를 사용한다.

## 체크포인트

- 권장 커밋: `docs: record environment check results`
