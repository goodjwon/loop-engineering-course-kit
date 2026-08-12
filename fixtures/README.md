# 합성 실습 데이터

이 디렉터리의 기업, 서비스, 종목, 상품, 판매처, 가격, URL은 모두 교육용 합성 데이터다. 실제 기업·상품·가격·투자 판단에 사용하지 않는다. `example.invalid` URL은 외부 요청을 발생시키지 않는 문서용 주소다.

## 프로젝트별 fixture

| 경로 | 프로젝트 | 용도 |
|---|---|---|
| `project-1/disclosures.json` | 공시 캘린더 | filed/expected 상태를 구분한 공시 4건. 초안 캘린더와 Automation 리허설 입력 |
| `project-2/companies.json` | 스타트업랭크 | 합성 기업·서비스 5건. listing_status와 service_status 포함 |
| `project-2/revenues.json` | 스타트업랭크 | 매출 레코드 5건. 동률·거래액 혼동·not_found 사례 포함 |
| `project-3/top30-sample.csv` | 특징주 분석기 | 상승률 내림차순 30행. 등락률·거래대금·동률 tie-break 사례 포함 |
| `project-4/observations-sample.json` | 최저가 검색기 | 네 판매처 관측 5건. final_price = sale + shipping + mandatory 검증용 |
| `project-4/<판매처>/*.html` | 최저가 검색기 | 판매처별 파싱 성공·실패 재현 fixture |

## 데이터 사용 규칙

- 정상 fixture는 수정하지 않는다. 오류 사례가 필요하면 별도 파일로 추가한다.
- 시각에는 timezone(+09:00 또는 Z)을 포함한다.
- 금액은 KRW 정수다.
- `labs/`의 기대 결과 수치는 모두 이 fixture에서 계산한 값이므로, fixture를 바꾸면 워크북 기대값과 어긋난다.

## 이전 심화 트랙 fixture

API/UI 분리 구성(FastAPI·SQLite) 실습에 쓰던 fixture는 `supplements/production-hardening/fixtures/`에 보존되어 있다. 본편 47개 항목에서는 사용하지 않는다.
