"""Sync the Fawha design system into every page.

fawha-ds.css is the single source of truth. Each page keeps an inlined copy
between <!-- ds:start --> and <!-- ds:end --> so it also works when opened as a
single file. Run after editing fawha-ds.css:  python build-ds.py
"""
import pathlib, re
here = pathlib.Path(__file__).parent
css = (here / 'fawha-ds.css').read_text(encoding='utf-8')
block = '<!-- ds:start -->\n<style>\n' + css + '</style>\n<!-- ds:end -->'
for page in sorted(here.glob('*.html')):
    s = page.read_text(encoding='utf-8')
    if '<!-- ds:start -->' not in s:
        continue
    s2 = re.sub(r'<!-- ds:start -->.*?<!-- ds:end -->', lambda m: block, s, flags=re.S)
    if s2 != s:
        page.write_text(s2, encoding='utf-8')
    print('synced', page.name)
