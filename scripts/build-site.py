#!/usr/bin/env python3
"""정적 HTML 사이트 빌드 스크립트.

키트의 Markdown 문서를 build/site/ 아래 HTML로 변환한다.
각 페이지는 상단 메뉴, 좌측 목차(같은 그룹의 문서 목록),
하단 이전·다음 문서 내비게이션을 포함한다.

사용법:
    python3 scripts/build-site.py            # 빌드만 수행
    python3 scripts/build-site.py --serve    # 빌드 후 http://localhost:8899 에서 확인
"""
from __future__ import annotations

import html
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'build' / 'site'

# 링크 재계산 컨텍스트: 원본 md 경로(ROOT 기준) → 출력 html 경로, 현재 변환 중인 페이지
LINKMAP: dict[str, str] = {}
CURRENT: dict[str, str] = {'src_dir': '', 'out_dir': ''}


# ---------------------------------------------------------------- markdown → html

def convert_inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', _convert_link, text)
    return text


def _convert_link(m: re.Match) -> str:
    import posixpath

    label, target = m.group(1), m.group(2)
    if '://' in target or target.startswith('#') or not target.endswith('.md'):
        return f'<a href="{target}">{label}</a>'
    # 원본 문서 위치 기준으로 대상 md의 ROOT 상대 경로를 구한 뒤, 빌드된 페이지가 있으면
    # 현재 출력 디렉터리 기준 상대 경로로 바꾼다. 빌드 대상이 아니면 텍스트로 남긴다.
    source_rel = posixpath.normpath(posixpath.join(CURRENT['src_dir'], target))
    out_rel = LINKMAP.get(source_rel)
    if out_rel is None:
        return f'<span class="deadlink" title="빌드 미포함 문서: {target}">{label}</span>'
    href = posixpath.relpath(out_rel, CURRENT['out_dir'] or '.')
    return f'<a href="{href}">{label}</a>'


def convert_markdown(text: str) -> str:
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    in_list: str | None = None

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            out.append(f'</{in_list}>')
            in_list = None

    while i < len(lines):
        line = lines[i]

        if line.startswith('```'):
            close_list()
            i += 1
            code: list[str] = []
            while i < len(lines) and not lines[i].startswith('```'):
                code.append(lines[i])
                i += 1
            out.append('<pre><code>' + html.escape('\n'.join(code)) + '</code></pre>')
            i += 1
            continue

        if line.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:|-]+\|$', lines[i + 1]):
            close_list()

            def cell_html(tag: str, raw: str) -> str:
                # 짧은 셀(번호·섹션·시간·링크 라벨)은 줄바꿈을 막아 두 줄이 되지 않게 한다.
                converted = convert_inline(raw)
                plain = re.sub(r'<[^>]+>', '', converted)
                cls = ' class="nw"' if len(plain) <= 10 else ''
                return f'<{tag}{cls}>{converted}</{tag}>'

            header = [cell_html('th', c.strip()) for c in line.strip('|').split('|')]
            out.append('<div class="table-wrap"><table><thead><tr>'
                       + ''.join(header) + '</tr></thead><tbody>')
            i += 2
            while i < len(lines) and lines[i].startswith('|'):
                cells = [cell_html('td', c.strip()) for c in lines[i].strip('|').split('|')]
                out.append('<tr>' + ''.join(cells) + '</tr>')
                i += 1
            out.append('</tbody></table></div>')
            continue

        m = re.match(r'^(#{1,4}) (.*)$', line)
        if m:
            close_list()
            level = len(m.group(1))
            out.append(f'<h{level}>{convert_inline(m.group(2))}</h{level}>')
            i += 1
            continue

        if re.match(r'^---+$', line.strip()):
            close_list()
            out.append('<hr>')
            i += 1
            continue

        if line.startswith('> '):
            close_list()
            quote: list[str] = []
            while i < len(lines) and lines[i].startswith('>'):
                quote.append(convert_inline(lines[i][1:].strip()))
                i += 1
            out.append('<blockquote><p>' + '<br>'.join(quote) + '</p></blockquote>')
            continue

        m = re.match(r'^- \[( |x)\] (.*)$', line)
        if m:
            if in_list != 'ul':
                close_list()
                out.append('<ul class="checklist">')
                in_list = 'ul'
            mark = '☑' if m.group(1) == 'x' else '☐'
            out.append(f'<li><span class="check">{mark}</span> {convert_inline(m.group(2))}</li>')
            i += 1
            continue

        m = re.match(r'^[-*] (.*)$', line)
        if m:
            if in_list != 'ul':
                close_list()
                out.append('<ul>')
                in_list = 'ul'
            out.append(f'<li>{convert_inline(m.group(1))}</li>')
            i += 1
            continue

        m = re.match(r'^\d+\. (.*)$', line)
        if m:
            if in_list != 'ol':
                close_list()
                out.append('<ol>')
                in_list = 'ol'
            out.append(f'<li>{convert_inline(m.group(1))}</li>')
            i += 1
            continue

        if not line.strip():
            close_list()
            i += 1
            continue

        close_list()
        out.append(f'<p>{convert_inline(line.strip())}</p>')
        i += 1

    close_list()
    return '\n'.join(out)


# ---------------------------------------------------------------- site structure

CSS = """
:root { --bg:#ffffff; --fg:#1d2129; --muted:#5f6672; --line:#e3e6eb;
        --accent:#245bcc; --accent-soft:#eef3fd; --code-bg:#f5f6f8; }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--fg);
  font-family:"Apple SD Gothic Neo","Pretendard","Noto Sans KR","Malgun Gothic",sans-serif;
  line-height:1.65; }
a { color:var(--accent); text-decoration:none; }
a:hover { text-decoration:underline; }
header.topbar { position:sticky; top:0; z-index:10; display:flex; align-items:center; gap:1.4rem;
  padding:0.65rem 1.2rem; background:#20252e; color:#fff; }
header.topbar .brand { font-weight:700; color:#fff; }
header.topbar nav { display:flex; gap:1rem; flex-wrap:wrap; }
header.topbar nav a { color:#c8cdd6; font-size:0.92rem; }
header.topbar nav a.active { color:#fff; font-weight:600; border-bottom:2px solid var(--accent); padding-bottom:2px; }
.layout { display:flex; max-width:1240px; margin:0 auto; min-height:calc(100vh - 48px); }
aside.toc { width:280px; flex:none; border-right:1px solid var(--line); padding:1.2rem 0.9rem 3rem;
  font-size:0.88rem; overflow-y:auto; max-height:calc(100vh - 48px); position:sticky; top:48px; }
aside.toc h2 { font-size:0.8rem; color:var(--muted); text-transform:uppercase;
  letter-spacing:0.04em; margin:1.1rem 0 0.35rem; }
aside.toc a { display:block; color:var(--fg); padding:0.18rem 0.45rem; border-radius:5px; }
aside.toc a:hover { background:var(--accent-soft); text-decoration:none; }
aside.toc a.current { background:var(--accent-soft); color:var(--accent); font-weight:600; }
aside.toc a.lec { display:flex; gap:0.4em; }
aside.toc a.lec .num { flex:none; min-width:2em; text-align:right; color:var(--muted); }
aside.toc a.lec.current .num { color:var(--accent); }
aside.toc a.lec .t { flex:1; min-width:0; }
main { flex:1; min-width:0; padding:1.6rem 2.2rem 3rem; }
main h1 { font-size:1.55rem; line-height:1.4; border-bottom:2px solid var(--line); padding-bottom:0.5rem; }
main h2 { font-size:1.22rem; margin-top:2rem; }
main h3 { font-size:1.05rem; margin-top:1.5rem; }
pre { background:var(--code-bg); border:1px solid var(--line); border-radius:8px;
  padding:0.85rem 1rem; overflow-x:auto; font-size:0.86rem; line-height:1.5; }
code { font-family:"SF Mono",Menlo,Consolas,monospace; font-size:0.9em;
  background:var(--code-bg); padding:0.1em 0.35em; border-radius:4px; }
pre code { background:none; padding:0; }
.table-wrap { overflow-x:auto; }
table { border-collapse:collapse; width:100%; font-size:0.9rem; margin:0.8rem 0; }
th, td { border:1px solid var(--line); padding:0.45rem 0.6rem; text-align:left; vertical-align:top; }
th { background:var(--code-bg); white-space:nowrap; }
th.nw, td.nw { white-space:nowrap; }
blockquote { margin:1rem 0; padding:0.6rem 1rem; border-left:4px solid var(--accent);
  background:var(--accent-soft); border-radius:0 8px 8px 0; }
ul.checklist { list-style:none; padding-left:0.4rem; }
ul.checklist .check { color:var(--accent); margin-right:0.3rem; }
nav.pager { display:flex; justify-content:space-between; gap:1rem; margin-top:3rem;
  border-top:1px solid var(--line); padding-top:1.1rem; }
nav.pager a { display:block; max-width:46%; padding:0.6rem 0.9rem; border:1px solid var(--line);
  border-radius:8px; font-size:0.88rem; }
nav.pager a:hover { border-color:var(--accent); text-decoration:none; }
nav.pager .label { display:block; color:var(--muted); font-size:0.75rem; margin-bottom:0.15rem; }
nav.pager .next { margin-left:auto; text-align:right; }
@media (max-width: 900px) { aside.toc { display:none; } main { padding:1.2rem 1rem 3rem; } }
"""

PAGE = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Loop Engineering</title>
<link rel="stylesheet" href="{rel}assets/style.css">
</head>
<body>
<header class="topbar">
  <a class="brand" href="{rel}index.html">Loop Engineering</a>
  <nav>{menu}</nav>
</header>
<div class="layout">
<aside class="toc">{toc}</aside>
<main>
{content}
<nav class="pager">{pager}</nav>
</main>
</div>
</body>
</html>
"""

MENU = [
    ('index.html', '홈'),
    ('guide/03-lecture-map.html', '강의 맵'),
    ('lectures/01-loop-engineering-core.html', '강의 대본'),
    ('labs/README.html', '실습 워크북'),
    ('guide/MASTER-GUIDE.html', '마스터 가이드'),
]


def page_title(md_path: Path) -> str:
    for line in md_path.read_text(encoding='utf-8').splitlines():
        if line.startswith('# '):
            return line[2:].strip()
    return md_path.stem


def short_title(title: str) -> str:
    return title if len(title) <= 46 else title[:44] + '…'


def build() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / 'assets').mkdir(parents=True)
    (OUT / 'assets' / 'style.css').write_text(CSS, encoding='utf-8')

    # 순서가 있는 페이지 목록: (소스, 출력 상대경로, 그룹)
    map_text = (ROOT / '03-lecture-map.md').read_text(encoding='utf-8')
    lecture_rows = re.findall(r'^\| (\d+) \| (섹션 \d+) \| (.+?) \| [\d:미표기]+ \| \[대본\]\(lectures/([^)]+)\) \|',
                              map_text, re.M)

    pages: list[tuple[Path, str, str]] = [(ROOT / 'README.md', 'index.html', 'guide')]
    for doc in ['MASTER-GUIDE.md',
                'docs/00-course-blueprint.md', 'docs/01-instructor-guide.md',
                'docs/02-learner-guide.md', '03-lecture-map.md',
                'docs/05-recording-checklist.md', 'docs/06-assessment-rubric.md',
                'docs/07-curriculum-alignment.md', 'docs/RELEASE-NOTES.md']:
        pages.append((ROOT / doc, f'guide/{Path(doc).stem}.html', 'guide'))
    for _, _, _, doc in lecture_rows:
        pages.append((ROOT / 'lectures' / doc, f'lectures/{Path(doc).stem}.html', 'lectures'))
    for lab in sorted((ROOT / 'labs').glob('*.md')):
        name = 'README.html' if lab.name == 'README.md' else f'{lab.stem}.html'
        pages.append((lab, f'labs/{name}', 'labs'))

    titles = {out_rel: page_title(src) for src, out_rel, _ in pages}
    LINKMAP.clear()
    for src, out_rel, _ in pages:
        LINKMAP[src.relative_to(ROOT).as_posix()] = out_rel

    # 좌측 목차: 그룹별 문서 목록 (강의는 섹션별 소제목으로 묶는다)
    def toc_html(current: str, rel: str) -> str:
        parts: list[str] = []
        parts.append('<h2>문서</h2>')
        for src, out_rel, group in pages:
            if group != 'guide':
                continue
            cls = ' class="current"' if out_rel == current else ''
            label = '키트 소개' if out_rel == 'index.html' else titles[out_rel]
            parts.append(f'<a{cls} href="{rel}{out_rel}">{short_title(label)}</a>')
        parts.append('<h2>실습 워크북</h2>')
        for src, out_rel, group in pages:
            if group != 'labs':
                continue
            label = '워크북 안내' if out_rel == 'labs/README.html' else titles[out_rel]
            m = re.match(r'^(Lab \d+\.)\s*(.*)$', label)
            if m:
                cls = ' class="lec current"' if out_rel == current else ' class="lec"'
                parts.append(f'<a{cls} href="{rel}{out_rel}">'
                             f'<span class="num">{m.group(1)}</span>'
                             f'<span class="t">{short_title(m.group(2))}</span></a>')
            else:
                cls = ' class="current"' if out_rel == current else ''
                parts.append(f'<a{cls} href="{rel}{out_rel}">{short_title(label)}</a>')
        section = None
        for n, sec, title, doc in lecture_rows:
            if sec != section:
                parts.append(f'<h2>{sec}</h2>')
                section = sec
            out_rel = f'lectures/{Path(doc).stem}.html'
            cls = ' class="lec current"' if out_rel == current else ' class="lec"'
            parts.append(f'<a{cls} href="{rel}{out_rel}">'
                         f'<span class="num">{n}.</span><span class="t">{short_title(title)}</span></a>')
        return '\n'.join(parts)

    for idx, (src, out_rel, group) in enumerate(pages):
        depth = out_rel.count('/')
        rel = '../' * depth
        CURRENT['src_dir'] = src.relative_to(ROOT).parent.as_posix().replace('.', '')
        CURRENT['out_dir'] = str(Path(out_rel).parent).replace('.', '')
        content = convert_markdown(src.read_text(encoding='utf-8'))

        menu_html = ''.join(
            f'<a{" class=\"active\"" if (out_rel == href or (group == "lectures" and href.startswith("lectures/")) or (group == "labs" and href.startswith("labs/"))) else ""} '
            f'href="{rel}{href}">{label}</a>'
            for href, label in MENU)

        pager_parts = []
        if idx > 0:
            prev_rel = pages[idx - 1][1]
            pager_parts.append(f'<a class="prev" href="{rel}{prev_rel}">'
                               f'<span class="label">← 이전</span>{short_title(titles[prev_rel])}</a>')
        if idx < len(pages) - 1:
            next_rel = pages[idx + 1][1]
            pager_parts.append(f'<a class="next" href="{rel}{next_rel}">'
                               f'<span class="label">다음 →</span>{short_title(titles[next_rel])}</a>')

        out_path = OUT / out_rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(PAGE.format(
            title=html.escape(titles[out_rel]), rel=rel, menu=menu_html,
            toc=toc_html(out_rel, rel), content=content, pager=''.join(pager_parts)),
            encoding='utf-8')

    print(f'built {len(pages)} pages → {OUT.relative_to(ROOT)}')


def serve(port: int = 8899) -> None:
    import functools
    import http.server

    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
    print(f'serving http://localhost:{port} (중단: Ctrl+C)')
    http.server.ThreadingHTTPServer(('127.0.0.1', port), handler).serve_forever()


if __name__ == '__main__':
    build()
    if '--serve' in sys.argv:
        serve()
