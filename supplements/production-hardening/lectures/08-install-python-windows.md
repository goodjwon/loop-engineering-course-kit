# 8. 내 컴퓨터에 Python 설치하기 (Windows 환경)

- 구분: 섹션 2
- 권장 영상 길이: 03:06
- 시작 멘트: “Windows의 Python Install Manager를 사용해 Python과 프로젝트별 가상환경을 준비하겠습니다.”
- 종료 멘트: “Python 실행기와 가상환경 생성까지 확인했습니다.”

## 학습 목표

- 공식 Python Install Manager로 런타임을 설치한다.
- py 또는 python 명령으로 설치 상태를 확인한다.
- 프로젝트마다 `.venv`를 만들어 패키지를 격리한다.

## 시작 상태

- 기존 설치가 있으면 `py list`, `py -V`, `where python` 결과를 기록한다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–0:50 | Windows에서는 공식 Python Install Manager를 사용한다. 강의 호환 범위는 Python 3.12 이상으로 두고 녹화 검증 버전을 별도 기록한다. | 공식 Python 다운로드 또는 Store의 Install Manager를 보여준다. |
| 0:50–1:35 | 설치 후 `py list`로 런타임을 확인하고 필요한 안정 버전을 설치한다. | `py list`, 필요 시 `py install 3.14`, `py -V`를 실행한다. |
| 1:35–2:25 | 프로젝트 전역에 패키지를 설치하지 않는다. 빈 폴더에서 `.venv`를 만들고 활성화한다. | `py -m venv .venv`와 PowerShell 활성화 명령을 실행한다. |
| 2:25–3:06 | 활성화된 환경에서 Python 경로가 `.venv`를 가리키는지 확인하고 비활성화한다. | `python -c "import sys; print(sys.executable)"`, `deactivate`를 실행한다. |

## Codex 실습 프롬프트

이 강의는 설치·운영 안내 중심이므로 별도 구현 프롬프트가 없습니다.

## 수강생 실습 지시

1. Python Install Manager와 안정 버전을 설치한다.
2. 빈 실습 폴더에 `.venv`를 만든다.
3. 활성화 상태에서 실행기 경로를 확인한다.

## Verification Gate

- [ ] `py list` 또는 `python --version`이 정상 동작한다.
- [ ] `.venv` 활성화 후 Python 실행 경로가 프로젝트 내부를 가리킨다.
- [ ] `.venv/`가 `.gitignore`에 포함된다.

## 자주 발생하는 문제와 복구

- **python 명령이 Store로 이동**: `py` 명령을 우선 사용하고 App execution aliases와 기존 PATH 충돌을 확인한다.
- **PowerShell 실행 정책으로 활성화 실패**: 정책을 무작정 완화하지 말고 현재 프로세스 범위 또는 `cmd` 활성화 방법을 안내한다.
- **여러 Python 설치 충돌**: `py list`와 `where python`으로 기준 런타임을 명시한다.

## 체크포인트

- 권장 커밋: `docs: record Python environment`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- macOS 수강생용 보충 자료에는 `python3 -m venv .venv`와 공식 macOS Python 안내를 포함한다.
