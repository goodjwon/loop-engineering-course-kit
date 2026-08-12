# 39. 최저가 검색기 요구사항과 합법적 수집 경계

- 구분: 프로젝트 4
- 권장 영상 길이: 18:00
- 시작 멘트: “최저가 검색을 구현하기 전에 무엇을 가격으로 볼지, 어떤 판매처를 어떤 방식으로 수집할지 안전 경계부터 고정하겠습니다.”
- 종료 멘트: “총비용 비교 기준과 허용된 데이터 접근 방식이 PRD와 소스 등록부에 명확히 기록되었습니다.”

## 학습 목표

- 상품 동일성·판매처·가격·배송비·쿠폰의 정의를 고정한다.
- API·fixture·허용된 공개 페이지 우선의 수집 정책을 작성한다.
- 로그인·CAPTCHA·접근제한·rate-limit 우회 금지를 수용 기준에 반영한다.

## 시작 상태

- `fixtures/products.json`과 프로젝트 4 마스터 프롬프트를 연다.
- 실제 판매처 연결은 약관·robots·API 조건 확인 전 범위 밖으로 둔다.

## 강사용 진행 대본

| 구간 | 강사 멘트·설명 | 화면에서 할 일 |
|---|---|---|
| 0:00–2:10 | 완성 화면은 표시가만 비교하지 않는다. 동일 variant에 대해 상품가, 배송비, 즉시 적용 가능한 비용을 합친 comparable total을 보여준다. | 잘못된 최저가와 올바른 총비용 비교를 시연한다. |
| 2:10–4:35 | product, variant, offer, seller를 분리한다. 모델명·용량·색상·상태가 다르면 같은 최저가 표에 넣지 않는다. | fixture의 productId와 variantKey를 확인한다. |
| 4:35–6:55 | 쿠폰·회원가·카드 할인은 사용자마다 달라 기본 total에 자동 포함하지 않는다. 조건부 혜택으로 별도 표시한다. | 가격 구성 요소 표를 작성한다. |
| 6:55–9:20 | Data Source Register에 소유자, 공식 API 여부, 인증, 호출 한도, 이용 조건, robots, 저장 가능 필드, 보존 기간을 기록한다. | 템플릿에 fixture source부터 등록한다. |
| 9:20–11:45 | 허용 우선순위는 공식 API, 제휴 feed, 사용 허가된 공개 endpoint, fixture다. 로그인·CAPTCHA·접근제한·rate-limit 우회는 구현하지 않는다. | 범위 안/밖 표를 화면에 고정한다. |
| 11:45–14:10 | 갱신 주기와 판매처 부하를 함께 설계한다. 기본 fixture 주기는 짧게 시연하되 live는 source별 최소 주기와 backoff를 따른다. | schedule 정책 초안을 작성한다. |
| 14:10–16:00 | 가격 정확성뿐 아니라 재고 상태, 기준시각, 통화, 배송 지역, 출처를 최저가 표시의 필수 조건으로 둔다. | 수용 기준 12개를 작성한다. |
| 16:00–18:00 | Policy Reviewer와 Product Agent가 소스 접근·동일성·조건부 가격의 모순을 검토하고 P0를 반영한다. | PRD와 data-sources.md 체크포인트를 커밋한다. |

## Codex 실습 프롬프트

```text
프로젝트 4의 코드를 수정하지 말고 PRD와 데이터 소스 등록부를 작성해라.

정의할 것:
- Product, Variant, Seller, Offer, PriceObservation
- 상품 동일성 키: model, capacity/size, color, condition 등
- basePrice, shippingFee, unavoidableFee, conditionalDiscount
- comparableTotal 계산 범위
- stockStatus, currency, observedAt, sourceUrl
- 기본 배송 지역과 세금 처리

데이터 접근 원칙:
1. 공식 API
2. 제휴/허가 feed
3. 명시적으로 허용된 공개 페이지
4. 합성 fixture

금지:
- 로그인 또는 세션 탈취
- CAPTCHA 우회
- robots/접근제한/rate-limit 우회
- 숨겨진 비공개 API 악용
- 판매처 약관을 확인하지 않은 live 수집

쿠폰·회원가·카드 할인은 조건부 가격으로 분리하고 기본 최저가에 자동 포함하지 마라.
Policy Reviewer, Data Agent, Product Agent로 독립 검토해 수용 기준과 범위 밖을 확정해라.
```

## 수강생 실습 지시

1. fixture 상품 두 개의 variant 동일성 규칙을 작성한다.
2. 표시가와 comparableTotal의 차이를 손으로 계산한다.
3. DATA_SOURCE_REGISTER에 fixture와 가상 live source 한 건을 등록한다.
4. 금지된 수집 방식이 범위 밖에 명시됐는지 검토한다.

## Verification Gate

- [ ] 서로 다른 variant가 같은 가격 비교에 섞이지 않는다.
- [ ] 조건부 할인과 필수 비용이 구분된다.
- [ ] 각 offer에 출처와 observedAt이 필수다.
- [ ] 로그인·CAPTCHA·제한 우회가 구현 범위 밖이다.
- [ ] 실제 소스 연결에는 이용 조건 검토 게이트가 있다.

## 자주 발생하는 문제와 복구

- **표시가만으로 최저가 정의**: 배송비와 불가피 비용을 포함한 comparableTotal을 별도 계산한다.
- **쿠폰을 모든 사용자 가격으로 처리**: 조건·만료·대상 정보를 별도 필드로 두고 기본 총비용에서 제외한다.
- **live 수집부터 시작**: fixture Adapter로 계약과 UI를 완성한 뒤 허가된 source만 단계적으로 추가한다.

## 체크포인트

- 권장 커밋: `docs: define safe price comparison scope`
- 강의 종료 전 `git status`와 검증 결과를 화면에 남깁니다.

## 강사 메모

- 법률 자문을 대신하지 않으며, 실제 판매처 연결 전 해당 서비스의 최신 조건을 별도로 검토하게 합니다.
