#!/usr/bin/env python3
"""과정 키트 정합성 검증기.

03-lecture-map.md를 기준으로 강의 파일·시간·필수 섹션·fixture·링크를 대조한다.
- 시간 표기 강의 46개, 상세 합계 10:37:49 (38,269초)
- 47번 항목은 시간 미표기 이벤트 공지
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import csv
import json
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


# 1) 강의 맵 파싱: 번호, 섹션, 시간(47강은 미표기), 문서 경로
map_text = (ROOT / '03-lecture-map.md').read_text(encoding='utf-8')
rows = []
for line in map_text.splitlines():
    m = re.match(r'^\| (\d+) \| (섹션 \d+) \| .+ \| ([\d:]+|미표기) \| \[대본\]\(lectures/([^)]+)\) \|', line)
    if m:
        n, section, time_text, doc = int(m.group(1)), m.group(2), m.group(3), m.group(4)
        seconds = None
        if time_text != '미표기':
            minutes, secs = map(int, time_text.split(':'))
            seconds = minutes * 60 + secs
        rows.append((n, section, seconds, doc))

if [n for n, _, _, _ in rows] != list(range(1, 48)):
    fail(f'lecture map numbering is not continuous: {len(rows)} rows')
timed = [r for r in rows if r[2] is not None]
if len(timed) != 46:
    fail(f'expected 46 timed lessons, found {len(timed)}')
total = sum(r[2] for r in timed)
if total != 38269:
    fail(f'timed total mismatch: {total}s (expected 38269s = 10:37:49)')
if rows and rows[46][2] is not None:
    fail('lesson 47 must have no duration')

# 2) 섹션 합계 대조
expected_section_seconds = {
    '섹션 1': 25 * 60 + 27,
    '섹션 2': 23 * 60 + 21,
    '섹션 3': 37 * 60 + 6,
    '섹션 4': 48 * 60 + 38,
    '섹션 5': 3 * 3600 + 41 * 60 + 46,
    '섹션 6': 2 * 3600 + 15 * 60 + 21,
    '섹션 7': 2 * 3600 + 26 * 60 + 10,
}
actual = defaultdict(int)
for _, section, seconds, _ in rows:
    if seconds is not None:
        actual[section] += seconds
for section, expected in expected_section_seconds.items():
    if actual[section] != expected:
        fail(f'{section}: expected {expected}s, found {actual[section]}s')

# 3) 강의 파일 존재·필수 섹션·시간 일치
required_headings = [
    '## 학습 목표', '## 시작 상태', '## 강사용 진행 대본',
    '## Codex 실습 프롬프트', '## 수강생 실습 지시',
    '## Verification Gate', '## 자주 발생하는 문제와 복구',
    '## 체크포인트', '## 강사 메모',
]
for n, _, seconds, doc in rows:
    path = ROOT / 'lectures' / doc
    if not path.is_file():
        fail(f'missing lecture file: lectures/{doc}')
        continue
    text = path.read_text(encoding='utf-8')
    for heading in required_headings:
        if heading not in text:
            fail(f'{doc}: missing heading {heading}')
    if text.count('```') % 2:
        fail(f'{doc}: unbalanced fenced code block')
    if text.count('- [ ] ') < 3:
        fail(f'{doc}: fewer than 3 verification checks')
    m = re.search(r'원본 재생시간: (\d{1,2}):(\d{2})', text)
    if seconds is None:
        if m:
            fail(f'{doc}: lesson 47 must not declare a duration')
    else:
        if not m:
            fail(f'{doc}: missing 원본 재생시간')
        elif int(m.group(1)) * 60 + int(m.group(2)) != seconds:
            fail(f'{doc}: duration differs from lecture map')

lecture_files = sorted((ROOT / 'lectures').glob('[0-9][0-9]-*.md'))
if len(lecture_files) != 47:
    fail(f'expected 47 lecture files, found {len(lecture_files)}')

# 4) fixture 형식 (supplements 제외)
for path in (ROOT / 'fixtures').rglob('*.json'):
    try:
        json.loads(path.read_text(encoding='utf-8-sig'))
    except Exception as exc:
        fail(f'{path.relative_to(ROOT)}: invalid JSON: {exc}')
for path in (ROOT / 'fixtures').rglob('*.csv'):
    try:
        with path.open(encoding='utf-8-sig', newline='') as handle:
            rows_csv = list(csv.reader(handle))
        if len(rows_csv) < 2:
            fail(f'{path.relative_to(ROOT)}: CSV has no data rows')
        if len(set(len(row) for row in rows_csv)) != 1:
            fail(f'{path.relative_to(ROOT)}: inconsistent CSV column count')
    except Exception as exc:
        fail(f'{path.relative_to(ROOT)}: invalid CSV: {exc}')

# 5) 프로젝트별 fixture 계약
top30 = ROOT / 'fixtures/project-3/top30-sample.csv'
if top30.is_file():
    with top30.open(encoding='utf-8-sig', newline='') as handle:
        data = list(csv.DictReader(handle))
    if len(data) != 30:
        fail(f'top30-sample.csv: expected 30 rows, found {len(data)}')
    changes = [float(r['change_percent']) for r in data]
    if changes != sorted(changes, reverse=True):
        fail('top30-sample.csv: not sorted by change_percent descending')
    if 'trading_value_krw' not in (data[0] if data else {}):
        fail('top30-sample.csv: missing trading_value_krw column')
else:
    fail('missing fixtures/project-3/top30-sample.csv')

obs_path = ROOT / 'fixtures/project-4/observations-sample.json'
if obs_path.is_file():
    obs = json.loads(obs_path.read_text(encoding='utf-8'))['observations']
    retailers = {o['retailer'] for o in obs}
    for retailer in ('oliveyoung', 'marketkurly', 'gmarket', 'elevenst'):
        if retailer not in retailers:
            fail(f'observations-sample.json: missing retailer {retailer}')
    for o in obs:
        if o['collection_status'] == 'success':
            if o['final_price'] != o['sale_price'] + o['shipping_fee'] + o['mandatory_fee']:
                fail(f"observations-sample.json: final_price mismatch for {o['retailer']}/{o['seller_name']}")
else:
    fail('missing fixtures/project-4/observations-sample.json')

# 6) 상대 링크 (supplements 내부 문서는 이전 구조 기준본이므로 제외)
link_pattern = re.compile(r'\[[^\]]+\]\(([^)]+)\)')
for markdown in ROOT.rglob('*.md'):
    if 'supplements' in markdown.parts or 'build' in markdown.parts:
        continue
    text = markdown.read_text(encoding='utf-8')
    for target in link_pattern.findall(text):
        target = target.split('#', 1)[0].strip()
        if not target or '://' in target or target.startswith('mailto:'):
            continue
        resolved = (markdown.parent / target).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            fail(f'{markdown.relative_to(ROOT)}: link escapes kit root: {target}')
            continue
        if not resolved.exists():
            fail(f'{markdown.relative_to(ROOT)}: broken local link: {target}')

# 7) 필수 파일
required_paths = [
    'README.md', 'MASTER-GUIDE.md', 'ALL-LECTURE-SCRIPTS.md', '03-lecture-map.md',
    'docs/07-curriculum-alignment.md', 'docs/RELEASE-NOTES.md', 'docs/MANIFEST.md',
    'docs/verification_report.txt', 'scripts/build-site.py',
    'labs/README.md', 'labs/lab-01-loop-basics.md', 'labs/lab-02-environment.md',
    'labs/lab-03-disclosure-calendar.md', 'labs/lab-04-startup-rank.md',
    'labs/lab-05-featured-stocks.md', 'labs/lab-06-price-tracker.md',
    'scripts/labs/check-p1.py', 'scripts/labs/check-p2.py',
    'scripts/labs/check-p3.py', 'scripts/labs/check-p4.py',
    'fixtures/project-1/disclosures.json', 'fixtures/project-2/companies.json',
    'templates/AGENTS.md', 'templates/PRD.md', 'templates/EVENT_END_CARD.md',
    'prompts/00-orchestrator.md', 'scripts/check-env.sh', 'scripts/verify.sh',
    'starter-repo/AGENTS.md',
    'supplements/course-completion-checklist.md',
    'supplements/production-hardening/README.md',
]
for relative in required_paths:
    if not (ROOT / relative).is_file():
        fail(f'missing required file: {relative}')

if errors:
    print('Course kit validation failed:')
    for item in errors:
        print(f'  - {item}')
    sys.exit(1)

print('Course kit validation passed.')
print(f'  Lectures: {len(lecture_files)} (timed: {len(timed)})')
print('  Exact timed duration: 10:37:49')
print(f'  JSON fixtures: {len(list((ROOT / "fixtures").rglob("*.json")))}')
print(f'  CSV fixtures: {len(list((ROOT / "fixtures").rglob("*.csv")))}')
print(f'  HTML fixtures: {len(list((ROOT / "fixtures").rglob("*.html")))}')
