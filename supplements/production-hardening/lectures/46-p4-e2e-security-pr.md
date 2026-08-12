# 46. E2E·보안·최종 Verification Loop와 PR

- 구분: 프로젝트 4
- 권장 영상 길이: 18:00
- 시작 멘트: “상품 수집부터 비교·이력·알림까지 전체 루프를 오류 주입과 보안 검토로 닫고 최종 PR을 만들겠습니다.”
- 종료 멘트: “합성 판매처 기준 전체 시나리오와 실패 시나리오가 검증된 프로젝트 4 PR이 완성되었습니다.”

## 학습 목표

- 수집→저장→API→UI→알림 E2E를 자동화한다.
- SSRF·secret·XSS·과도한 요청·데이터 무결성을 검증한다.
- 최종 PR에 실제 판매처 연결 전 체크리스트를 포함한다.

## 시작 상태

- 39~45강 기능과 테스트가 모두 같은 브랜치에 있어야 한다.
- 실제 판매처 URL·계정·토큰은 사용하지 않는다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:05 | E2E의 기준 시나리오는 SellerA/B fixture 수집, 정규화, 최저가 계산, UI 표시, 가격 변화, 알림 1건 생성이다. | 시나리오 표와 기대 결과를 보여준다. |
| 2:05–4:35 | 테스트 clock과 mock transport로 첫 관측과 두 번째 가격 인하 관측을 실행한다. DB·API·UI·AlertEvent를 한 흐름으로 확인한다. | E2E 실행과 artifact를 기록한다. |
| 4:35–7:00 | 실패 시나리오는 A 429, B 정상, stale A 제외, B 최저가 유지, run partial success다. | 부분 실패 E2E를 실행한다. |
| 7:00–9:25 | URL 입력을 사용자가 직접 제공하는 기능이 생길 경우 SSRF 방어가 필요하다. 현재 MVP는 등록된 source와 allowlist만 호출하게 한다. | 허용되지 않은 localhost/private IP URL 테스트를 확인한다. |
| 9:25–11:45 | UI의 seller/product 문자열 escape, 외부 링크 안전 속성, API 입력 제한, DB 제약, 로그 secret scan을 실행한다. | 악성 상품명과 긴 입력 테스트를 보여준다. |
| 11:45–13:50 | 요청 예산과 concurrency invariant를 검증하고, Adapter가 robots·약관 우회 기능을 포함하지 않는지 diff를 검색한다. | 네트워크 호출 카운트와 정책 검사를 기록한다. |
| 13:50–15:35 | Reviewer Sub Agent가 전체 diff를 데이터 정확성·보안·운영·UI로 나눠 읽기 전용 검토한다. P0/P1만 반영한다. | 리뷰 결과를 처리한다. |
| 15:35–18:00 | PR에 아키텍처, fixture 실행법, E2E 증거, 데이터 소스 정책, 실제 source onboarding gate, 알려진 한계를 작성하고 최종 verify를 통과한다. | 최종 PR 본문과 clean Git 상태를 보여준다. |

## Codex 실습 프롬프트

```text
프로젝트 4의 최종 E2E, 보안 검증, PR 준비를 수행해라.

E2E 정상 시나리오:
1. SellerA/B fixture collect
2. normalized observations 저장
3. comparable offers API
4. UI 공동/단독 최저가 표시
5. 다음 slot 가격 인하
6. history 갱신
7. AlertEvent 정확히 1건

부분 실패 시나리오:
- A rate_limited
- B success
- A stale/excluded
- B 결과 유지
- run partial_success

보안/무결성:
- 등록된 seller allowlist 외 URL 호출 금지
- localhost/private/link-local target 거부 테스트
- product/seller 문자열 HTML escape
- 외부 링크 안전 속성
- API 입력 길이·enum·range 검증
- secret/cookie/raw payload log scan
- DB foreign key/unique invariant
- source별 request budget/concurrency invariant
- CAPTCHA/login/rate-limit/robots 우회 코드 없음

Reviewer Sub Agent를 읽기 전용으로 실행하고 PR 본문에 live source onboarding checklist와 fixture 한계를 작성해라.
```

## 수강생 실습 지시

1. 정상 E2E와 부분 실패 E2E를 실행한다.
2. 악성 문자열·허용되지 않은 URL·과도한 입력 테스트를 실행한다.
3. Reviewer P0/P1을 반영하고 전체 verify를 재실행한다.
4. PR 본문에 source onboarding gate를 작성한다.

## Verification Gate

- [ ] 정상 E2E에서 알림이 정확히 한 건 생성된다.
- [ ] 한 판매처 429가 다른 판매처 정상 결과를 지우지 않는다.
- [ ] 등록되지 않은/private target 요청이 거부된다.
- [ ] 비밀·쿠키·전체 payload가 코드·로그·artifact에 없다.
- [ ] PR에 실제 판매처 연결 전 약관·API·rate limit 검토 절차가 있다.

## 자주 발생하는 문제와 복구

- **E2E가 실제 네트워크에 의존**: mock transport와 고정 clock으로 전환해 결정론적으로 만든다.
- **URL allowlist가 문자열 prefix 비교**: 파싱된 scheme/host/IP를 검증하고 DNS rebinding 방어 경계를 문서화한다.
- **보안 리뷰 중 범위가 무한 확장**: 현재 위협 모델의 P0/P1을 처리하고 추가 강화는 후속 이슈로 분리한다.

## 체크포인트

- 권장 커밋: `test: complete price tracker E2E and security review`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 성공 화면뿐 아니라 검증 근거를 함께 보여줍니다.
