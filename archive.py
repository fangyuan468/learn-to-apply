"""Build the chronological list from the same links readers use."""
import argparse
import datetime
import os
import re
import subprocess
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote


def links(page):
    section = ''
    for line in page.read_text().splitlines():
        if line.startswith('- ') and '[' not in line:
            section = line[2:]
        for title, href in re.findall(r'\[([^\]]*)\]\(([^)]+\.md)\)', line):
            if '://' in href:
                continue
            path = Path(os.path.normpath(page.parent / unquote(href)))
            if path != Path('archive.md') and not path.is_file():
                raise SystemExit(f'{page} 找不到 {path}')
            yield path, section, title


def articles():
    pages = set(Path('docs').rglob('*.md')) - {Path('docs/MAINTAIN.md')}
    indexes = {p for p in pages if p.name == 'README.md'}
    entries = {}
    for page in [Path('_sidebar.md'), *sorted(indexes)]:
        for path, section, title in links(page):
            if not title.strip():
                raise SystemExit(f'{page} 缺少标题 {path}')
            if page in indexes:
                section = entries.get(page, ('', ''))[1]
            entries.setdefault(path, (section, title))
    missing = pages - entries.keys()
    if missing:
        raise SystemExit(f'导航缺少 {sorted(map(str, missing))}')
    for page in [Path('README.md'), Path('featured.md'), *sorted(pages - indexes)]:
        list(links(page))  # 同时检查首页、精选和正文中的本地文章链接。
    return {p: entries[p] for p in pages - indexes}


def first_year(path):
    history = subprocess.check_output(
        ['git', 'log', '--follow', '--format=%as', '--', str(path)], text=True
    ).splitlines()
    return int(history[-1][:4]) if history else datetime.date.today().year


def archive():
    groups = defaultdict(list)
    for path, (section, title) in articles().items():
        if path.parent.name == 'AI':
            heading = path.read_text().lstrip().splitlines()[0]
            if heading.startswith('# '):
                title = heading[2:]
        groups[first_year(path)].append((section, path, title))
    lines = ['# 按年份归档', '',
             '按 Git 可追溯的首次入库年份整理，含早期迁入的文章和题解。新稿暂按整理年份归档。'
             '同年按主题排列，可用浏览器的页内查找定位标题。']
    for year, rows in sorted(groups.items(), reverse=True):
        lines.extend(['', f'## {year} 年 · {len(rows)} 篇'])
        previous = None
        for section, path, title in sorted(rows):
            if section != previous:
                lines.extend(['', '### ' + section, ''])
                previous = section
            lines.append(f'- [{title}]({path})')
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = Path('archive.md')
    content = archive()
    if args.check:
        if not output.exists() or output.read_text() != content:
            raise SystemExit('归档需要更新，请运行 python3 archive.py')
    else:
        output.write_text(content)
