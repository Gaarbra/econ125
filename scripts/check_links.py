"""Verify every relative link and #anchor in the repo resolves (GitHub slug rules)."""
import re, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def slug(h):
    h = h.strip().lower()
    h = ''.join(c for c in h if c.isalnum() or c in ' -_' or unicodedata.category(c).startswith('L'))
    return h.replace(' ', '-')

def anchors(path):
    out, seen = set(), {}
    in_code = False
    for line in path.read_text().splitlines():
        if line.startswith('```'):
            in_code = not in_code
        if in_code:
            continue
        m = re.match(r'^(#{1,6})\s+(.*)', line)
        if m:
            s = slug(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', m.group(2)))
            n = seen.get(s, 0); seen[s] = n + 1
            out.add(s if n == 0 else f'{s}-{n}')
    return out

bad = 0
for md in ROOT.rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)', md.read_text()):
        if target.startswith('http'):
            continue
        file, _, frag = target.partition('#')
        dest = (md.parent / file).resolve() if file else md
        if not dest.exists():
            print(f'MISSING FILE  {md.relative_to(ROOT)} -> {target}'); bad += 1; continue
        if frag and dest.suffix == '.md' and frag not in anchors(dest):
            print(f'MISSING ANCHOR {md.relative_to(ROOT)} -> {target}'); bad += 1
print('broken links:', bad)
sys.exit(1 if bad else 0)
