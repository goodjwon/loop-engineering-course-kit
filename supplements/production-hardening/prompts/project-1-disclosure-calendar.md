# 프로젝트 1 마스터 프롬프트: 공시 캘린더

```text
공시 캘린더의 최소 수직 슬라이스를 구현해라.

도메인 규칙:
- 실제 접수된 공시는 status=filed다.
- 규칙으로 계산한 미래 일정은 status=expected다.
- filed와 expected를 같은 색·라벨로 표시하지 않는다.
- 모든 항목에 source, sourceUrl, fetchedAt을 보존한다.
- 기본 모드는 fixtures/disclosures.json을 사용한다.
- OPEN_DART_API_KEY가 있고 DATA_MODE=live일 때만 OpenDART Adapter를 사용한다.
- 외부 장애 시 마지막 성공 캐시 또는 명시적 오류 상태를 반환한다.

필수 API:
GET /api/disclosures?from=YYYY-MM-DD&to=YYYY-MM-DD&query=&type=&status=

필수 UI:
- 월 이동
- 회사명 검색
- 공시 유형과 filed/expected 필터
- 날짜별 목록
- 상세 원문 링크
- loading, empty, error 상태

검증:
- 날짜 경계 테스트
- 정정 공시 중복 처리 테스트
- 미래 항목을 filed로 표시하지 않는 테스트
- API 키가 번들에 포함되지 않는 확인
```
