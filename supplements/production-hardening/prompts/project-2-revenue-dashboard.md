# 프로젝트 2 마스터 프롬프트: 매출 대시보드

```text
합성 CSV를 읽어 웹서비스 매출 순위와 추세를 제공하는 대시보드를 구현해라.

지표 정의:
- grossRevenue와 netRevenue를 섞지 않는다.
- currency와 period를 필수 필드로 둔다.
- 순위는 같은 currency, 같은 period, 같은 metric 안에서만 계산한다.
- 동률은 competition ranking(1,2,2,4)을 사용한다.
- 증감률은 이전 기간이 0 또는 없을 때 null과 이유를 반환한다.

필수 API:
GET /api/revenue/ranking?period=&metric=&currency=&segment=
GET /api/revenue/timeseries?serviceId=&metric=&currency=
GET /api/revenue/compare?serviceIds=&from=&to=&metric=&currency=

필수 UI:
- KPI 카드
- 순위표
- 추세 차트
- 기간·지표·통화·세그먼트 필터
- URL에 필터 상태 반영
- loading, empty, error 상태

Sub Agent:
- 데이터 정규화 검토
- API 계약 검토
- 차트·접근성 검토
- 테스트 경계값 검토
```
